import streamlit as st

st.set_page_config(
    page_title="Calculadora de Liquidez",
    page_icon="📊",
    layout="centered",
)

st.title("📊 Calculadora de Índices de Liquidez")
st.markdown("Preencha os valores do balanço patrimonial para calcular os índices de liquidez.")

# ── Legenda ──────────────────────────────────────────────────────────────────
with st.expander("ℹ️ Legenda das siglas"):
    st.markdown(
        """
| Sigla | Descrição |
|-------|-----------|
| **AC** | Ativo Circulante |
| **PC** | Passivo Circulante |
| **RLP** | Realizável a Longo Prazo |
| **ELP** | Exigível a Longo Prazo |
| **ESTQ** | Estoques |
| **DISP** | Disponível (caixa, bancos, aplicações de curto prazo) |
"""
    )

st.divider()

# ── Entradas ─────────────────────────────────────────────────────────────────
st.subheader("Dados do Balanço Patrimonial")

col1, col2 = st.columns(2)

with col1:
    ac = st.number_input(
        "Ativo Circulante (AC)",
        min_value=0.0, value=0.0, step=1000.0, format="%.2f",
        help="Total do ativo circulante da empresa",
    )
    rlp = st.number_input(
        "Realizável a Longo Prazo (RLP)",
        min_value=0.0, value=0.0, step=1000.0, format="%.2f",
        help="Direitos realizáveis após o exercício seguinte",
    )
    estq = st.number_input(
        "Estoques (ESTQ)",
        min_value=0.0, value=0.0, step=1000.0, format="%.2f",
        help="Valor total dos estoques da empresa",
    )

with col2:
    pc = st.number_input(
        "Passivo Circulante (PC)",
        min_value=0.0, value=0.0, step=1000.0, format="%.2f",
        help="Total do passivo circulante da empresa",
    )
    elp = st.number_input(
        "Exigível a Longo Prazo (ELP)",
        min_value=0.0, value=0.0, step=1000.0, format="%.2f",
        help="Obrigações com vencimento após o exercício seguinte",
    )
    disp = st.number_input(
        "Disponível (DISP)",
        min_value=0.0, value=0.0, step=1000.0, format="%.2f",
        help="Caixa, bancos e aplicações de curto prazo",
    )

st.divider()

# ── Cálculo ───────────────────────────────────────────────────────────────────
def interpretar(valor, tipo):
    if valor > 1:
        return "🟢 Boa liquidez — a empresa cobre suas obrigações"
    elif valor == 1:
        return "🟡 Liquidez equilibrada — cobre exatamente as obrigações"
    else:
        return "🔴 Liquidez insuficiente — pode ter dificuldade em pagar obrigações"


if st.button("Calcular Índices", type="primary", use_container_width=True):

    if pc == 0:
        st.error("⚠️ O Passivo Circulante (PC) não pode ser zero. Informe um valor válido.")
    else:
        lc = ac / pc
        ls = (ac - estq) / pc
        li = disp / pc
        lg = (ac + rlp) / (pc + elp) if (pc + elp) != 0 else None

        st.subheader("Resultados")

        r1, r2 = st.columns(2)
        r3, r4 = st.columns(2)

        with r1:
            st.metric(label="Liquidez Corrente (LC)", value=f"{lc:.4f}")
            st.caption(f"**Fórmula:** LC = AC / PC")
            st.caption(f"= {ac:,.2f} / {pc:,.2f}")
            st.caption(interpretar(lc, "LC"))

        with r2:
            st.metric(label="Liquidez Seca (LS)", value=f"{ls:.4f}")
            st.caption(f"**Fórmula:** LS = (AC − ESTQ) / PC")
            st.caption(f"= ({ac:,.2f} − {estq:,.2f}) / {pc:,.2f}")
            st.caption(interpretar(ls, "LS"))

        with r3:
            if lg is not None:
                st.metric(label="Liquidez Geral (LG)", value=f"{lg:.4f}")
                st.caption(f"**Fórmula:** LG = (AC + RLP) / (PC + ELP)")
                st.caption(f"= ({ac:,.2f} + {rlp:,.2f}) / ({pc:,.2f} + {elp:,.2f})")
                st.caption(interpretar(lg, "LG"))
            else:
                st.metric(label="Liquidez Geral (LG)", value="—")
                st.caption("PC + ELP = 0, não é possível calcular.")

        with r4:
            st.metric(label="Liquidez Imediata (LI)", value=f"{li:.4f}")
            st.caption(f"**Fórmula:** LI = DISP / PC")
            st.caption(f"= {disp:,.2f} / {pc:,.2f}")
            st.caption(interpretar(li, "LI"))

        st.divider()

        # ── Tabela resumo ─────────────────────────────────────────────────────
        st.subheader("Resumo")
        dados = {
            "Índice": ["Liquidez Corrente (LC)", "Liquidez Seca (LS)", "Liquidez Geral (LG)", "Liquidez Imediata (LI)"],
            "Fórmula": ["AC / PC", "(AC − ESTQ) / PC", "(AC + RLP) / (PC + ELP)", "DISP / PC"],
            "Valor": [
                f"{lc:.4f}", f"{ls:.4f}",
                f"{lg:.4f}" if lg is not None else "—",
                f"{li:.4f}",
            ],
            "Situação": [
                interpretar(lc, "LC"), interpretar(ls, "LS"),
                interpretar(lg, "LG") if lg is not None else "—",
                interpretar(li, "LI"),
            ],
        }
        st.table(dados)

        with st.expander("📖 O que significa cada índice?"):
            st.markdown(
                """
**Liquidez Corrente (LC)** — Indica se a empresa consegue pagar suas dívidas de curto prazo
com seus ativos circulantes. Quanto maior, melhor.

**Liquidez Seca (LS)** — Semelhante à corrente, mas exclui os estoques (menos líquidos).
É um teste mais rigoroso da capacidade de pagamento.

**Liquidez Geral (LG)** — Considera também os ativos e obrigações de longo prazo.
Avalia a saúde financeira global da empresa.

**Liquidez Imediata (LI)** — Mede a capacidade de quitar dívidas de curto prazo
usando apenas o caixa e equivalentes disponíveis imediatamente.
"""
            )
