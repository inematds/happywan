import { prices, calculate } from "./precos.mjs";
const form = document.querySelector("#custo");
const fields = form.elements;
for (const [id, value] of Object.entries(prices)) fields.provider.add(new Option(value.label, id));

function updateResolutions() {
  const previous = fields.resolution.value || "720";
  fields.resolution.replaceChildren();
  for (const rate of Object.keys(prices[fields.provider.value].rates)) {
    fields.resolution.add(new Option(rate + "p", rate));
  }
  if ([...fields.resolution.options].some(option => option.value === previous)) fields.resolution.value = previous;
}

function show() {
  const values = Object.fromEntries(new FormData(form));
  const status = document.querySelector("#estado");
  const outputs = ["single", "total", "perApproved"];
  try {
    const cost = calculate({ provider: values.provider, resolution: values.resolution, input: +values.input,
      output: +values.output, attempts: +values.attempts, approved: +values.approved });
    for (const key of outputs) {
      document.querySelector("#" + key).textContent = cost[key] === null ? "Nenhuma aprovada" :
        cost.unit === "USD" ? new Intl.NumberFormat("pt-BR", { style: "currency", currency: "USD" }).format(cost[key]) :
        new Intl.NumberFormat("pt-BR", { maximumFractionDigits: 2 }).format(cost[key]) + " créditos";
    }
    status.textContent = "";
  } catch (error) {
    for (const key of outputs) document.querySelector("#" + key).textContent = "—";
    status.textContent = error.message;
  }
}
fields.provider.addEventListener("change", () => { updateResolutions(); show(); });
form.addEventListener("submit", event => { event.preventDefault(); show(); });
updateResolutions();
show();
