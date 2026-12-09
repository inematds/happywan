export const prices = {
  "alibaba-standard": { label: "Alibaba · Singapura · Standard", unit: "USD", input: true, rates: {480:.05,720:.10,1080:.20} },
  "alibaba-prime": { label: "Alibaba · Singapura · Prime", unit: "USD", input: true, rates: {720:.14} },
  "fal": { label: "fal · Standard · preço de lista", unit: "USD", input: true, rates: {480:.05,720:.10,1080:.20} },
  "higgs": { label: "Higgsfield · Standard · base sem vídeo", unit: "créditos", input: false, rates: {480:1.75,720:3.50,1080:6.75} },
  "higgs-prime": { label: "Higgsfield · Prime · base sem vídeo", unit: "créditos", input: false, rates: {720:4.75} },
};

export function calculate({ provider, resolution, input, output, attempts, approved }) {
  const model = prices[provider];
  const rate = model?.rates[resolution];
  if (!rate) throw new Error("Resolução sem tarifa conferida neste cenário.");
  if (!Number.isFinite(input) || input < 0 || input > 45 ||
      !Number.isFinite(output) || output < 2 || output > 45 ||
      !Number.isInteger(attempts) || attempts < 1 || attempts > 200 ||
      !Number.isInteger(approved) || approved < 0 || approved > attempts) {
    throw new Error("Escolha saída de 2 a 45 s, entrada de 0 a 45 s e aprovações entre zero e o total de tentativas.");
  }
  if (!model.input && input > 0) throw new Error("A tarifa de referência do Higgsfield aqui cobre apenas a geração sem vídeo de entrada.");
  const single = (input + output) * rate;
  const total = single * attempts;
  return { single, total, perApproved: approved > 0 ? total / approved : null, unit: model.unit };
}
