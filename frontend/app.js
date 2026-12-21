"use strict";

/**
 * GasLab Frontend MVP v1.0
 * Espelho deterministico em JavaScript das regras N01 a N04 (vigencia 2026) de motor.py.
 * Todos os valores monetarios internos sao manipulados exclusivamente em centavos inteiros.
 */

const REGRAS_2026 = Object.freeze({
  faixas: Object.freeze([
    Object.freeze({ rotulo: "1ª Faixa (até 10 m³)", teto: 10, preco: 300 }),
    Object.freeze({ rotulo: "2ª Faixa (11 a 20 m³)", teto: 20, preco: 400 }),
    Object.freeze({ rotulo: "3ª Faixa (acima de 20 m³)", teto: null, preco: 500 }),
  ]),
  fixa: 800,
  tolerancia: 1,
});

/**
 * Formata um valor inteiro em centavos para moeda brasileira (ex.: 10300 -> "R$ 103,00").
 */
function formatarReais(centavos) {
  const sinal = centavos < 0 ? "-" : "";
  const absoluto = Math.abs(centavos);
  const reais = Math.floor(absoluto / 100);
  const resto = String(absoluto % 100).padStart(2, "0");
  return `${sinal}R$ ${reais},${resto}`;
}

/**
 * Valida os cinco campos segundo N01 e N03, retornando o valor cobrado em centavos inteiros.
 */
function validarFatos(fatos) {
  if (typeof fatos.mes !== "string" || !/^2026-(0[1-9]|1[0-2])$/.test(fatos.mes)) {
    throw new Error("Competência sem cobertura (N01.3): informe um mês de 2026 no formato 2026-MM.");
  }

  const inteiros = [fatos.anterior, fatos.atual, fatos.consumo];
  if (
    inteiros.some((v) => typeof v !== "number" || !Number.isInteger(v) || v < 0) ||
    fatos.atual - fatos.anterior !== fatos.consumo
  ) {
    throw new Error("Revise leituras e consumo (N01.2): use inteiros não negativos com Atual − Anterior = Consumo.");
  }

  const cobradoLimpo = typeof fatos.cobrado === "string" ? fatos.cobrado.trim().replace(",", ".") : "";
  if (!/^[0-9]+\.[0-9]{2}$/.test(cobradoLimpo)) {
    throw new Error("Valor cobrado inválido (N03.3): use duas casas decimais como 106.00.");
  }

  return Number.parseInt(cobradoLimpo.replace(".", ""), 10);
}

/**
 * Executa o calculo progressivo identico ao motor.py e retorna o laudo congelado.
 */
function auditarFatura(fatos, opcoes = { confirmado: true }) {
  if (!opcoes || opcoes.confirmado !== true) {
    throw new Error("Revisão pendente (N04.3): marque o Portão de Confirmação Humana antes de calcular.");
  }

  const cobradoCentavos = validarFatos(fatos);
  let inicio = 0;
  const parcelas = [];

  for (const faixa of REGRAS_2026.faixas) {
    const fim = faixa.teto === null ? fatos.consumo : Math.min(fatos.consumo, faixa.teto);
    const volume = Math.max(0, fim - inicio);
    parcelas.push(
      Object.freeze({
        rotulo: faixa.rotulo,
        volume,
        preco: faixa.preco,
        subtotal: volume * faixa.preco,
      })
    );
    inicio = fim;
  }

  const somaFaixas = parcelas.reduce((acc, p) => acc + p.subtotal, 0);
  const esperado = somaFaixas + REGRAS_2026.fixa;
  const delta = cobradoCentavos - esperado;
  const status = Math.abs(delta) <= REGRAS_2026.tolerancia ? "CONFERE" : "DIVERGE";

  const explicacao =
    `${status} | ${fatos.consumo} m³ (N01) | ` +
    `${parcelas.map((p) => formatarReais(p.subtotal)).join(" + ")} (N02) + ` +
    `${formatarReais(REGRAS_2026.fixa)} (N03) = ${formatarReais(esperado)}. ` +
    `Cobrado menos esperado = ${formatarReais(delta)} (N04).`;

  return Object.freeze({
    fatos: Object.freeze({ ...fatos }),
    parcelas: Object.freeze(parcelas),
    fixa: REGRAS_2026.fixa,
    cobrado: cobradoCentavos,
    esperado,
    delta,
    status,
    explicacao,
  });
}

// Exemplos didaticos pre-carregados (INCREMENTO FUTURO - Tarefa 3B: adicionar exemplo consumo zero)
const EXEMPLOS_GASLAB = Object.freeze({
  celina: Object.freeze({ mes: "2026-11", anterior: 120, atual: 145, consumo: 25, cobrado: "106.00" }),
  g052: Object.freeze({ mes: "2026-11", anterior: 1005, atual: 1015, consumo: 10, cobrado: "38.00" }),
});

/**
 * Inicializacao da interface no navegador (ignorada quando executada no Node.js pelo CI).
 */
function iniciarInterface() {
  const form = document.getElementById("form-fatura");
  if (!form) return;

  const campos = {
    mes: document.getElementById("mes"),
    anterior: document.getElementById("anterior"),
    atual: document.getElementById("atual"),
    consumo: document.getElementById("consumo"),
    cobrado: document.getElementById("cobrado"),
    confirmado: document.getElementById("confirmado"),
  };

  const elementos = {
    alertaErro: document.getElementById("alerta-erro"),
    painelResultado: document.getElementById("painel-resultado"),
    pillStatus: document.getElementById("pill-status"),
    kpiEsperado: document.getElementById("kpi-esperado"),
    kpiCobrado: document.getElementById("kpi-cobrado"),
    kpiDelta: document.getElementById("kpi-delta"),
    corpoParcelas: document.getElementById("corpo-parcelas"),
    explicacaoTextual: document.getElementById("explicacao-textual"),
  };

  function carregarExemplo(exemplo) {
    campos.mes.value = exemplo.mes;
    campos.anterior.value = String(exemplo.anterior);
    campos.atual.value = String(exemplo.atual);
    campos.consumo.value = String(exemplo.consumo);
    campos.cobrado.value = exemplo.cobrado;
    campos.confirmado.checked = true;
    executarAuditoriaInterface();
  }

  function executarAuditoriaInterface() {
    elementos.alertaErro.classList.add("oculto");
    elementos.alertaErro.textContent = "";

    const fatos = {
      mes: campos.mes.value.trim(),
      anterior: Number(campos.anterior.value),
      atual: Number(campos.atual.value),
      consumo: Number(campos.consumo.value),
      cobrado: campos.cobrado.value.trim(),
    };

    try {
      const laudo = auditarFatura(fatos, { confirmado: campos.confirmado.checked });
      elementos.painelResultado.classList.remove("oculto");

      elementos.pillStatus.textContent = laudo.status;
      elementos.pillStatus.className = `pill-status ${laudo.status.toLowerCase()}`;

      elementos.kpiEsperado.textContent = formatarReais(laudo.esperado);
      elementos.kpiCobrado.textContent = formatarReais(laudo.cobrado);
      elementos.kpiDelta.textContent = formatarReais(laudo.delta);

      elementos.corpoParcelas.innerHTML = "";
      for (const p of laudo.parcelas) {
        const linha = document.createElement("tr");
        linha.innerHTML =
          `<td>${p.rotulo}</td>` +
          `<td>N02</td>` +
          `<td>${p.volume} m³</td>` +
          `<td>${formatarReais(p.preco)}/m³</td>` +
          `<td><strong>${formatarReais(p.subtotal)}</strong></td>`;
        elementos.corpoParcelas.appendChild(linha);
      }

      const linhaFixa = document.createElement("tr");
      linhaFixa.innerHTML =
        `<td>Tarifa Fixa de Disponibilidade</td>` +
        `<td>N03</td>` +
        `<td>Mensal</td>` +
        `<td>${formatarReais(laudo.fixa)}</td>` +
        `<td><strong>${formatarReais(laudo.fixa)}</strong></td>`;
      elementos.corpoParcelas.appendChild(linhaFixa);

      elementos.explicacaoTextual.textContent = laudo.explicacao;
    } catch (erro) {
      elementos.painelResultado.classList.add("oculto");
      elementos.pillStatus.textContent = "REVISAR";
      elementos.pillStatus.className = "pill-status";
      elementos.alertaErro.textContent = erro.message;
      elementos.alertaErro.classList.remove("oculto");
    }
  }

  form.addEventListener("submit", (evento) => {
    evento.preventDefault();
    executarAuditoriaInterface();
  });

  document.getElementById("btn-exemplo-celina").addEventListener("click", () => carregarExemplo(EXEMPLOS_GASLAB.celina));
  document.getElementById("btn-exemplo-g052").addEventListener("click", () => carregarExemplo(EXEMPLOS_GASLAB.g052));
  document.getElementById("btn-sincronizar-consumo").addEventListener("click", () => {
    const diff = Number(campos.atual.value) - Number(campos.anterior.value);
    if (Number.isInteger(diff) && diff >= 0) {
      campos.consumo.value = String(diff);
    }
  });

  executarAuditoriaInterface();
}

if (typeof document !== "undefined") {
  document.addEventListener("DOMContentLoaded", iniciarInterface);
}
