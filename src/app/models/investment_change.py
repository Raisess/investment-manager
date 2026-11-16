import __core.model as model

from app.models.investment import InvestmentModel

@model.dataclass
class InvestmentChangeModel(model.Model):
  id: str = model.field(default_factory=model.Model.GenUUID)
  created_at: str = None
  updated_at: str = None # @TODO: add to migration
  change: float = None
  description: str = None # @TODO: add to migration

  investment_id: str = None
  fk_investment: InvestmentModel = None
