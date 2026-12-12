
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import unicodedata

# =====================================================
# CONFIGURACIÓN GENERAL
# =====================================================

st.set_page_config(
    page_title="Finanzas Inteligentes",
    page_icon="💰",
    layout="wide"
)

# =====================================================
# FUNCIONES MATEMÁTICAS
# =====================================================

def calcular_interes_simple(aportaciones, tasa, tiempo):

    total_meses = len(aportaciones)

    total_aportado = sum(aportaciones)

    interes = 0

    for mes, aportacion in enumerate(aportaciones):

        meses_restantes = total_meses - mes - 1

        interes += aportacion * tasa * (meses_restantes / 12)

    monto = total_aportado + interes

    return interes, monto


def calcular_interes_compuesto(aportaciones, tasa, tiempo, frecuencia):

    tasa_periodica = tasa / frecuencia

    tasa_mensual = (
        (1 + tasa_periodica) ** (frecuencia / 12)
    ) - 1

    monto = 0
    total_aportado = 0

    for aportacion in aportaciones:

        monto = monto * (1 + tasa_mensual)

        monto += aportacion

        total_aportado += aportacion

    interes = monto - total_aportado

    return interes, monto


def calcular_valor_presente(valor_futuro, tasa, tiempo, frecuencia):

    periodos = frecuencia * tiempo

    tasa_periodica = tasa / frecuencia

    valor_presente = valor_futuro / (
        (1 + tasa_periodica) ** periodos
    )

    return valor_presente


# =====================================================
# FUNCIONES PARA GENERAR DATOS DE LAS GRÁFICAS
# =====================================================

def generar_datos(aportaciones, tasa, tiempo, frecuencia):

    datos = []

    tasa_periodica = tasa / frecuencia

    tasa_mensual = (
        (1 + tasa_periodica) ** (frecuencia / 12)
    ) - 1

    monto_compuesto = 0
    total_aportado = 0
    monto_simple = 0

    for mes, aportacion in enumerate(aportaciones):

        # INTERÉS SIMPLE

        monto_simple += aportacion

        monto_simple += sum(
            aportaciones[indice] * tasa / 12
            for indice in range(mes)
        )

        # TOTAL APORTADO

        total_aportado += aportacion

        # INTERÉS COMPUESTO

        monto_compuesto = (
            monto_compuesto * (1 + tasa_mensual)
        ) + aportacion

        datos.append({

            "Mes": mes + 1,

            "Año": (mes + 1) / 12,

            "Aportación mensual": aportacion,

            "Total aportado": total_aportado,

            "Interés simple": monto_simple,

            "Interés compuesto": monto_compuesto

        })

    return pd.DataFrame(datos)


# =====================================================
# ASISTENTE EDUCATIVO
# =====================================================

def normalizar_texto(texto):

    texto = texto.lower().strip()

    texto = unicodedata.normalize(
        "NFD", texto
    )

    texto = "".join(
        caracter for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    return texto


def responder_pregunta(pregunta):

    pregunta = normalizar_texto(pregunta)

    # INTERÉS SIMPLE

    if any(palabra in pregunta for palabra in [
        "interes simple",
        "simple",
        "formula simple"
    ]):

        return """
### ¿Qué es el interés simple?

Es el dinero adicional que se gana o paga
sobre una cantidad inicial.

La característica principal es que los intereses
siempre se calculan sobre el capital inicial.

**Fórmula del interés:**

I = C × i × t

**Fórmula del monto final:**

M = C × (1 + i × t)

Donde:

- I = Interés generado.
- C = Capital inicial.
- i = Tasa de interés.
- t = Tiempo.

**Ejemplo:**

Si tienes $1,000 y ganas un 10% anual
durante 2 años:

Año 1: ganas $100.

Año 2: ganas otros $100.

Al final tendrás $1,200.
"""

    # INTERÉS COMPUESTO

    elif any(palabra in pregunta for palabra in [
        "interes compuesto",
        "compuesto",
        "formula compuesto"
    ]):

        return """
### ¿Qué es el interés compuesto?

Es cuando los intereses que ganas se suman
a tu capital y también empiezan a generar intereses.

Por eso se conoce como ganar intereses
sobre los intereses.

**Fórmula:**

VF = C × (1 + i)^t

Donde:

- VF = Valor futuro.
- C = Capital inicial.
- i = Tasa de interés.
- t = Tiempo.

**Ejemplo:**

Inviertes $1,000 al 10% anual durante 2 años.

Año 1: $1,100.

Año 2: $1,210.

Al final tendrás $1,210.

¡Tus intereses también generaron ganancias!
"""

    # VALOR PRESENTE

    elif any(palabra in pregunta for palabra in [
        "valor presente",
        "valor actual",
        "presente",
        "valor del dinero",
        "dinero hoy"
    ]):

        return """
### ¿Qué es el valor presente?

Es el valor que tiene hoy una cantidad
de dinero que recibirás en el futuro.

Nos permite saber cuánto vale actualmente
una cantidad futura.

**Fórmula:**

VP = VF / (1 + i)^t

Donde:

- VP = Valor presente.
- VF = Valor futuro.
- i = Tasa de interés.
- t = Tiempo.

**Ejemplo:**

Si recibirás $1,210 dentro de 2 años
y la tasa es del 10% anual:

VP = 1,210 / (1.10)^2

VP = $1,000

Esto significa que $1,000 de hoy equivalen
a $1,210 dentro de dos años bajo esa tasa.
"""

    # DIFERENCIAS

    elif any(palabra in pregunta for palabra in [
        "diferencia",
        "comparacion",
        "cual es mejor",
        "los tres"
    ]):

        return """
### Diferencias entre los tres conceptos

**Interés simple:**
Los intereses se calculan siempre sobre
el capital inicial.

**Interés compuesto:**
Los intereses generan nuevos intereses.

**Valor presente:**
Calcula cuánto vale hoy una cantidad futura.

La principal diferencia está en cómo
se calcula el crecimiento del dinero
y en qué momento queremos conocer su valor.
"""

    # CAPITAL

    elif "capital" in pregunta:

        return """
### ¿Qué es el capital?

Es la cantidad de dinero con la que empiezas
una inversión o un préstamo.

Por ejemplo:

Si inviertes $5,000, esos $5,000 son
tu capital inicial.
"""

    # TASA

    elif "tasa" in pregunta or "porcentaje" in pregunta:

        return """
### ¿Qué es la tasa de interés?

Es el porcentaje que se utiliza para calcular
cuánto dinero se gana o se paga.

Por ejemplo:

Una tasa del 10% significa que por cada
$100 se generan $10 de interés por periodo,
si las condiciones de cálculo son anuales.
"""

    # TIEMPO

    elif "tiempo" in pregunta or "anios" in pregunta:

        return """
### ¿Qué representa el tiempo?

Es la duración durante la cual el dinero
genera intereses.

Puede medirse en años, meses o días.

Es importante que el tiempo y la tasa
de interés utilicen periodos compatibles.
"""

    # AYUDA

    elif any(palabra in pregunta for palabra in [
        "ayuda",
        "hola",
        "que puedes hacer",
        "que sabes"
    ]):

        return """
¡Hola! Soy tu asistente de matemáticas financieras.

Puedo ayudarte a aprender sobre:

- Interés simple.
- Interés compuesto.
- Valor presente.
- Capital inicial.
- Tasas de interés.
- Tiempo y fórmulas financieras.

Escribe tu pregunta y te explicaré el concepto
con palabras sencillas y ejemplos.
"""

    else:

        return """
No encontré una respuesta específica
para esa pregunta.

Por ahora puedo ayudarte con:

- ¿Qué es el interés simple?
- ¿Cuál es la fórmula del interés compuesto?
- ¿Qué es el valor presente?
- ¿Cuál es la diferencia entre los tres?
- ¿Qué es el capital?
- ¿Qué significa la tasa de interés?

Intenta formular tu pregunta de otra manera.
"""






# =====================================================
# DISEÑO DE LA APLICACIÓN
# =====================================================

st.title("💰 Finanzas Inteligentes")

st.subheader(
    "Calculadora y asistente de matemáticas financieras"
)

st.write(
    "Aprende cómo crece tu dinero mediante "
    "el interés simple, compuesto y el valor presente."
)

st.divider()


# =====================================================
# PANEL DE ENTRADA DE DATOS
# =====================================================

st.header("📊 1. Ingresa tus datos")

col1, col2 = st.columns(2)

with col1:

    porcentaje = st.number_input(
        "📈 Interés anual (%)",
        min_value=0.0,
        max_value=100.0,
        value=10.0,
        step=0.5
    )

with col2:

    tiempo = st.number_input(
        "📅 Tiempo (años)",
        min_value=0.01,
        max_value=100.0,
        value=3.0,
        step=1.0
    )


frecuencia_opciones = {
    "Anual": 1,
    "Semestral": 2,
    "Trimestral": 4,
    "Mensual": 12
}

frecuencia_nombre = st.selectbox(
    "¿Cada cuánto se capitalizan los intereses?",
    list(frecuencia_opciones.keys())
)

frecuencia = frecuencia_opciones[frecuencia_nombre]

st.caption(
    "La tasa ingresada se interpreta como tasa nominal anual. "
    "Las aportaciones se realizan al final de cada mes."
)

st.divider()


# =====================================================
# APORTACIONES MENSUALES
# =====================================================

st.header("💵 2. Configura tus aportaciones mensuales")

st.write(
    "Indica cuánto dinero deseas aportar cada mes. "
    "Puedes colocar cantidades diferentes o dejar un mes en cero."
)

meses = [
    "Enero",
    "Febrero",
    "Marzo",
    "Abril",
    "Mayo",
    "Junio",
    "Julio",
    "Agosto",
    "Septiembre",
    "Octubre",
    "Noviembre",
    "Diciembre"
]

aportaciones_anuales = []

col1, col2, col3 = st.columns(3)

for i, mes in enumerate(meses):

    if i < 4:
        columna = col1
    elif i < 8:
        columna = col2
    else:
        columna = col3

    with columna:

        cantidad = st.number_input(
            f"Aportación de {mes}",
            min_value=0.0,
            value=0.0,
            step=100.0,
            key=f"aportacion_{mes}"
        )

        aportaciones_anuales.append(cantidad)


# =====================================================
# REPETIR APORTACIONES DURANTE EL PERIODO
# =====================================================

total_meses = int(round(tiempo * 12))

aportaciones = [
    aportaciones_anuales[mes % 12]
    for mes in range(total_meses)
]

total_aportado = sum(aportaciones)

st.metric(
    "Total de aportaciones durante el periodo",
    f"${total_aportado:,.2f}"
)

st.divider()


# =====================================================
# CÁLCULOS
# =====================================================

tasa = porcentaje / 100

interes_simple, monto_simple = calcular_interes_simple(
    aportaciones,
    tasa,
    tiempo
)

interes_compuesto, monto_compuesto = calcular_interes_compuesto(
    aportaciones,
    tasa,
    tiempo,
    frecuencia
)


# =====================================================
# VALOR PRESENTE
# =====================================================

st.header("💰 3. Calcula el valor presente")

valor_futuro_objetivo = st.number_input(
    "¿Qué cantidad de dinero quieres recibir en el futuro?",
    min_value=0.01,
    value=float(round(monto_compuesto, 2)),
    step=500.0
)

valor_presente = calcular_valor_presente(
    valor_futuro_objetivo,
    tasa,
    tiempo,
    frecuencia
)




# =====================================================
# RESULTADOS
# =====================================================

st.header("📋 4. Resultados de tu inversión")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Interés simple",
        f"${interes_simple:,.2f}"
    )

    st.metric(
        "Monto final simple",
        f"${monto_simple:,.2f}"
    )

with col2:

    st.metric(
        "Interés compuesto",
        f"${interes_compuesto:,.2f}"
    )

    st.metric(
        "Monto final compuesto",
        f"${monto_compuesto:,.2f}"
    )

with col3:

    st.metric(
        "Valor presente",
        f"${valor_presente:,.2f}"
    )

    st.metric(
        "Dinero futuro objetivo",
        f"${valor_futuro_objetivo:,.2f}"
    )


st.success(
    f"Al finalizar los {tiempo:g} años, "
    f"habrás aportado ${total_aportado:,.2f} "
    f"y tendrás ${monto_compuesto:,.2f} "
    "utilizando interés compuesto."
)


# =====================================================
# EXPLICACIÓN DE LOS RESULTADOS
# =====================================================

st.subheader("🧠 ¿Qué significan tus resultados?")

with st.expander("Ver explicación del interés simple"):

    st.write(
        f"Realizaste aportaciones por un total de "
        f"${total_aportado:,.2f}."
    )

    st.write(
        f"Generaste ${interes_simple:,.2f} "
        "de intereses durante el periodo."
    )

    st.write(
        f"Tu dinero final sería ${monto_simple:,.2f}."
    )


with st.expander("Ver explicación del interés compuesto"):

    st.write(
        f"Realizaste aportaciones por un total de "
        f"${total_aportado:,.2f}."
    )

    st.write(
        f"Generaste ${interes_compuesto:,.2f} "
        "de intereses."
    )

    st.write(
        f"Tu dinero final sería ${monto_compuesto:,.2f}."
    )

    diferencia = monto_compuesto - monto_simple

    st.write(
        f"La diferencia frente al interés simple "
        f"es de ${diferencia:,.2f}."
    )


with st.expander("Ver explicación del valor presente"):

    st.write(
        f"Tu meta futura es recibir "
        f"${valor_futuro_objetivo:,.2f}."
    )

    st.write(
        f"Su equivalente de hoy es "
        f"${valor_presente:,.2f}."
    )

    st.write(
        "Esto significa que, bajo la tasa y "
        "frecuencia seleccionadas, ese dinero "
        "actual podría crecer hasta alcanzar "
        "tu objetivo futuro."
    )


# =====================================================
# GRÁFICA DE CRECIMIENTO
# =====================================================

st.divider()

st.header("📈 5. Gráfica del crecimiento del dinero")

df = generar_datos(
    aportaciones,
    tasa,
    tiempo,
    frecuencia
)

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=df["Mes"],
        y=df["Interés simple"],
        mode="lines",
        name="Interés simple",
        line=dict(color="#3498DB", width=3)
    )
)

fig.add_trace(
    go.Scatter(
        x=df["Mes"],
        y=df["Interés compuesto"],
        mode="lines",
        name="Interés compuesto",
        line=dict(color="#2ECC71", width=3)
    )
)

fig.add_trace(
    go.Scatter(
        x=df["Mes"],
        y=df["Total aportado"],
        mode="lines",
        name="Total aportado",
        line=dict(color="#E67E22", width=2, dash="dash")
    )
)

fig.update_layout(
    title="Comparación del crecimiento del dinero mes a mes",
    xaxis_title="Mes",
    yaxis_title="Dinero acumulado ($)",
    hovermode="x unified",
    template="plotly_white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =====================================================
# TABLA DE CRECIMIENTO
# =====================================================

st.subheader("📅 Evolución de tus aportaciones")

st.dataframe(
    df.rename(columns={
        "Mes": "Mes número",
        "Año": "Tiempo (años)",
        "Aportación mensual": "Aportación del mes ($)",
        "Total aportado": "Total aportado ($)",
        "Interés simple": "Monto con interés simple ($)",
        "Interés compuesto": "Monto con interés compuesto ($)"
    }).style.format({
        "Tiempo (años)": "{:.2f}",
        "Aportación del mes ($)": "${:,.2f}",
        "Total aportado ($)": "${:,.2f}",
        "Monto con interés simple ($)": "${:,.2f}",
        "Monto con interés compuesto ($)": "${:,.2f}"
    }),
    use_container_width=True,
    hide_index=True
)


# =====================================================
# GRÁFICA DE INTERESES
# =====================================================

st.subheader("📊 Comparación de los intereses generados")

fig2 = go.Figure()

fig2.add_trace(
    go.Bar(
        x=["Interés simple", "Interés compuesto"],
        y=[interes_simple, interes_compuesto],
        marker_color=["#3498DB", "#2ECC71"],
        text=[
            f"${interes_simple:,.2f}",
            f"${interes_compuesto:,.2f}"
        ],
        textposition="outside"
    )
)

fig2.update_layout(
    title="Intereses totales generados",
    yaxis_title="Intereses ($)",
    template="plotly_white"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# =====================================================
# ASISTENTE EDUCATIVO
# =====================================================

st.divider()

st.header("🤖 6. Asistente de matemáticas financieras")

st.write(
    "¿Tienes dudas sobre los cálculos o quieres "
    "aprender algún concepto? Escribe tu pregunta."
)

# Preguntas sugeridas

col1, col2, col3 = st.columns(3)

if "pregunta" not in st.session_state:
    st.session_state.pregunta = ""

with col1:

    if st.button("¿Qué es el interés simple?"):
        st.session_state.pregunta = "¿Qué es el interés simple?"

with col2:

    if st.button("¿Qué es el interés compuesto?"):
        st.session_state.pregunta = "¿Qué es el interés compuesto?"

with col3:

    if st.button("¿Qué es el valor presente?"):
        st.session_state.pregunta = "¿Qué es el valor presente?"


pregunta = st.text_input(
    "Escribe aquí tu pregunta:",
    key="pregunta",
    placeholder="Ejemplo: ¿Cuál es la fórmula del interés compuesto?"
)

if st.button("Consultar asistente", type="primary"):

    if pregunta.strip():

        respuesta = responder_pregunta(pregunta)

        st.session_state.respuesta = respuesta

    else:

        st.warning("Primero escribe una pregunta.")


if "respuesta" in st.session_state:

    st.markdown("### 💡 Respuesta del asistente")

    st.markdown(st.session_state.respuesta)


# =====================================================
# PIE DE PÁGINA
# =====================================================

st.divider()

st.caption(
    "Finanzas Inteligentes | Herramienta educativa "
    "de matemáticas financieras."
)

st.caption(
    "Los resultados son simulaciones matemáticas "
    "y no consideran impuestos, comisiones ni inflación."
)
