from __core.plugins.database.sql.sqlite import SQLite
from __core.repository import Repository

from app.models import InvestmentChangeModel

class InvestmentChangeRepository(Repository):
  def __init__(self):
    self.__table = "investment_changes"
    self.__database = SQLite()

  def create(self, data: InvestmentChangeModel) -> str:
    self.__database.insert(self.__table, data.to_dict())
    return data.id

  def create_batch(self, data: list[InvestmentChangeModel]) -> None:
    self.__database.batch_insert(self.__table, "id", [item.to_dict() for item in data])

  def update(self, id: str, new_data: InvestmentChangeModel) -> None:
    self.__database.update(self.__table, { "id": id }, new_data.to_dict())

  # @NOTE: always get the start of the week change to try to update
  def find_one(self, investment_id: str, after_date: str) -> InvestmentChangeModel | None:
    results = self.__database.select(
      table=self.__table,
      limit=1,
      order_by={ "created_at": "desc" },
      where={
        "investment_id": investment_id,
        "created_at": (">=", after_date)
      },
    )
    return InvestmentChangeRepository.__format(results[0]) if len(results) == 1 else None

  # @NOTE: one change row exists per investment per week, hence the DISTINCT date
  def find_previous_update_date(self, user_id: str) -> str | None:
    results = self.__database.query(
      """
        SELECT DISTINCT substr(replace(main_table.created_at, 'T', ' '), 1, 10) AS created_at
        FROM investment_changes AS main_table
          INNER JOIN investments AS fk_investment ON fk_investment.id = main_table.investment_id
        WHERE fk_investment.user_id = :user_id
        ORDER BY created_at DESC
        LIMIT 1 OFFSET 1
      """,
      { "user_id": user_id },
    )
    if not results:
      return None

    return str(results[0].get("created_at"))

  def find(self, investment_ids: list[str]) -> list[InvestmentChangeModel]:
    results = self.__database.select(
      table=self.__table,
      order_by={ "created_at": "asc" },
      where={ "investment_id": investment_ids },
    )
    return [InvestmentChangeRepository.__format(item) for item in results]

  def find_one_by_id(self, id: str) -> InvestmentChangeModel:
    results = self.__database.select(
      table=self.__table,
      limit=1,
      where={
        "id": id,
      },
    )
    return InvestmentChangeRepository.__format(results[0]) if len(results) == 1 else None

  @staticmethod
  def __format(data: dict) -> InvestmentChangeModel:
    return InvestmentChangeModel(
      id=data.get("id"),
      investment_id=data.get("investment_id"),
      created_at=str(data.get("created_at")),
      change=float(data.get("change")),
      description=data.get("description"),
    )
