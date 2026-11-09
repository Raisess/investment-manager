function recalculate(orignalWeeklyGains) {
  const target = document.getElementById("selected_gains");

  const elements = Array.from(document.querySelectorAll('[id^="check_"]'));
  const selected = elements.filter((el) => el.checked === true);
  if (selected.length === 0) {
    target.innerText = "Ganhos Selecionados: R$ 0.00";
    return;
  }

  const ids = selected.map((el) => el.id.split("_")[1]);

  const totalElements = Array.from(document.querySelectorAll('[id^="change_"]'));
  const selectedTotalElements = totalElements.filter((el) => ids.includes(el.id.split("_")[1]));
  const values = selectedTotalElements.map((el) => Number(el.innerText.split(" ")[1]));

  // Montlhy should come from python
  const weeklyTotalChanges = values.reduce((acc, curr) => acc + curr, 0);
  console.log(weeklyTotalChanges.toFixed(2))
  target.innerText = `Ganhos Selecionados: R$ ${weeklyTotalChanges.toFixed(2)}`;
}
