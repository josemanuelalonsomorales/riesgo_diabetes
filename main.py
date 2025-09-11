import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title='Simulador de Riesgo - Diabetes',
    page_icon='🍎',
    layout='centered',
)

key_num = 1

# Función imprimir alimentos
def imprimir_alimentos(alimentos):
    if alimentos:
        st.write("Alimentos consumidos:")
        for alimento, cantidad in alimentos:
            st.write(f"- {alimento}: {cantidad} {df[df['alimento'] == alimento]['unidad'].values[0]}")

# Función para cambiar de página con recarga inmediata
def cambiar_pagina(pagina):
    st.session_state.page = pagina
    st.rerun()

# Leemos el csv con los datos de ejemplo
df = pd.read_csv('food.csv')
df['alimento'] = df['alimento'].str.capitalize()

st.title('Simulador de Riesgo en Tiempo Real para Diabetes')
st.write("""
         Este simulador te permite evaluar tu riesgo de hipoglucemia e hiperglucemia en tiempo real, basado en tu nivel de glucosa y alimentación.
        """)

# Inicializar estado
if 'page' not in st.session_state:
    st.session_state.page = 'home'

# Página de inicio
if st.session_state.page == 'home':
    st.write("Selecciona una opción para comenzar:")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Niños"):
            cambiar_pagina('ninos')

    with col2:
        if st.button("Adultos"):
            cambiar_pagina('adultos')

# Página para niños
elif st.session_state.page == 'ninos':
    st.subheader("Niños")

    # Entrada del usuario
    glucosa_antes_de_comer = st.number_input('Nivel de glucosa en sangre antes de comer (mg/dL)', min_value=0, max_value=500, value=100)
    glucosa_despues_de_comer = st.number_input('Nivel de glucosa en sangre después de comer (mg/dL)', min_value=0, max_value=500, value=100)

    # Inicializar bandera en session_state
    if "mostrar_preguntas" not in st.session_state:
        st.session_state.mostrar_preguntas = False
    if "preguntar_alimentacion" not in st.session_state:
        st.session_state.preguntar_alimentacion = False
    if "hipoglucemia" not in st.session_state:
        st.session_state.hipoglucemia = False
    if "hiperglucemia" not in st.session_state:
        st.session_state.hiperglucemia = False
    if 'alimentos' not in st.session_state:
        st.session_state.alimentos = []
    if "suma_carbohidratos" not in st.session_state:
        st.session_state.suma_carbohidratos = 0

    # Botón para evaluar glucosa
    if st.button("Enviar nivel de glucosa"):
        st.session_state.glucosa_antes_de_comer = glucosa_antes_de_comer
        st.session_state.glucosa_despues_de_comer = glucosa_despues_de_comer

        if 80 <= glucosa_antes_de_comer <= 130 and 150 <= glucosa_despues_de_comer <= 180:
            st.success("El paciente está en un rango saludable de glucosa.")
            st.session_state.mostrar_preguntas = False
            st.session_state.preguntar_alimentacion = False
            st.session_state.alimentos = []
            st.session_state.suma_carbohidratos = 0

        if glucosa_antes_de_comer < 80 or glucosa_despues_de_comer < 150:
            st.session_state.mostrar_preguntas = True
            st.session_state.preguntar_alimentacion = False
            st.session_state.hipoglucemia = True
            st.session_state.hiperglucemia = False
            st.session_state.alimentos = []
            st.session_state.suma_carbohidratos = 0

        if glucosa_antes_de_comer > 130 or glucosa_despues_de_comer > 180:
            st.warning("El paciente podría estar en riesgo de hiperglucemia. Por favor, ingresa los alimentos consumidos.")
            st.session_state.mostrar_preguntas = False
            st.session_state.preguntar_alimentacion = True
            st.session_state.hipoglucemia = False
            st.session_state.hiperglucemia = True
            st.session_state.alimentos = []
            st.session_state.suma_carbohidratos = 0

    # Mostrar preguntas si corresponde
    if st.session_state.mostrar_preguntas:
        st.markdown("---")

        sed = st.radio("¿El paciente ha presentado sed en las últimas horas?", ['Sí', 'No'])
        orientacion = st.radio("¿El paciente sabe quién es y dónde está?", ['Orientado', 'Confuso', 'Desorientado'])
        verbal = st.radio("¿Cómo responde el paciente verbalmente?", ['Coherente', 'Incoherente', 'No responde'])
        motora = st.radio("¿Cómo responde el paciente a una orden simple (ej. levante la mano)?", ['Obedece', 'Movimiento inadecuado', 'No responde'])

        if st.button("Enviar respuestas"):
            st.session_state.sed = sed
            st.session_state.orientacion = orientacion
            st.session_state.verbal = verbal
            st.session_state.motora = motora

            if sed != 'Sí' and orientacion == 'Orientado' and verbal == 'Coherente' and motora == 'Obedece':
                st.success("El paciente no presenta signos de hipoglucemia.")
                st.session_state.preguntar_alimentacion = False
            else:
                st.warning("El paciente podría estar en riesgo de hipoglucemia. Por favor, ingresa los alimentos consumidos.")
                st.session_state.preguntar_alimentacion = True
                st.session_state.hipoglucemia = True
                st.session_state.hiperglucemia = False
                st.session_state.alimentos = []
                st.session_state.suma_carbohidratos = 0

    # Preguntar por alimentación si corresponde
    if st.session_state.preguntar_alimentacion:
        st.markdown("---")

        alimento = st.selectbox('Selecciona un alimento', df['alimento'])
        cantidad = st.number_input(f'Cantidad ({df[df["alimento"] == alimento]["unidad"].values[0]})', min_value=0, max_value=1000, value=10)

        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button('Agregar alimento'):
                # Buscar si el alimento ya está en la lista
                encontrado = False

                for i, (al, cant) in enumerate(st.session_state.alimentos):
                    if al == alimento:
                        st.session_state.alimentos[i] = (al, cant + cantidad)
                        encontrado = True
                        break

                # Si no estaba, lo agregamos nuevo
                if not encontrado:
                    st.session_state.alimentos.append((alimento, cantidad))

                if st.session_state.hipoglucemia:
                    st.session_state.mostrar_preguntas = True
                    st.session_state.preguntar_alimentacion = True
                
                if st.session_state.hiperglucemia:
                    st.session_state.mostrar_preguntas = False
                    st.session_state.preguntar_alimentacion = True

        with col2:
            if st.button("Enviar alimentos"):
                if st.session_state.alimentos:
                    st.session_state.suma_carbohidratos = sum(df[df['alimento'] == alimento]['carbohidratos'].values[0] * (cantidad / df[df['alimento'] == alimento]['cantidad'].values[0]) for alimento, cantidad in st.session_state.alimentos)

                    if st.session_state.hipoglucemia:
                        st.session_state.mostrar_preguntas = True
                        st.session_state.preguntar_alimentacion = True
                    
                    if st.session_state.hiperglucemia:
                        st.session_state.mostrar_preguntas = False
                        st.session_state.preguntar_alimentacion = True

                else:
                    st.error("Por favor, agrega al menos un alimento.")
        
        with col3:
            if st.button("Limpiar lista de alimentos"):
                st.session_state.alimentos.clear()

                st.session_state.alimentos = []
                st.session_state.suma_carbohidratos = 0

                if st.session_state.hipoglucemia:
                    st.session_state.mostrar_preguntas = True
                    st.session_state.preguntar_alimentacion = True
                
                if st.session_state.hiperglucemia:
                    st.session_state.mostrar_preguntas = False
                    st.session_state.preguntar_alimentacion = True

        imprimir_alimentos(st.session_state.alimentos)

        if st.session_state.suma_carbohidratos > 0:
            st.write(f"Total de carbohidratos consumidos: {st.session_state.suma_carbohidratos:.2f} gramos")
            
            if st.session_state.hipoglucemia and st.session_state.suma_carbohidratos < 15:
                st.error("""
                         El paciente está en riesgo de hipoglucemia. Se recomienda consumir:
                         - 10 panditas
                         - Jugo de 125 ml
                         - Cocacola de 125 ml
                         - 6 galletas maría
                         - 7 winis
                         """)
            
            if st.session_state.hipoglucemia and st.session_state.suma_carbohidratos >= 15:
                st.error("""
                         El paciente está en riesgo de hipoglucemia. Se recomienda acudir al médico.
                         """)

            if st.session_state.hiperglucemia:
                st.error("""
                         El paciente está en riesgo de hiperglucemia. Se recomienda:
                         - Tomar muchos líquidos sin azúcar
                         - Medir cetonas en orina
                         Si no corrige, acudir al médico.
                         """)
                
            if st.session_state.hipoglucemia:
                st.session_state.mostrar_preguntas = True
                st.session_state.preguntar_alimentacion = True
                    
            if st.session_state.hiperglucemia:
                st.session_state.mostrar_preguntas = False
                st.session_state.preguntar_alimentacion = True

    # Botón para volver
    if st.button("← Volver al menú"):
        st.session_state.page = 'home'
        st.session_state.mostrar_preguntas = False
        st.session_state.hipoglucemia = False
        st.session_state.hiperglucemia = False
        st.session_state.alimentos = []
        st.session_state.suma_carbohidratos = 0
        st.session_state.mostrar_preguntas = False
        st.session_state.preguntar_alimentacion = False
        st.rerun()

# Página para adultos
elif st.session_state.page == 'adultos':
    st.subheader("Adultos")

    # Entrada del usuario
    glucosa_antes_de_comer = st.number_input('Nivel de glucosa en sangre antes de comer (mg/dL)', min_value=0, max_value=500, value=100)
    glucosa_despues_de_comer = st.number_input('Nivel de glucosa en sangre después de comer (mg/dL)', min_value=0, max_value=500, value=100)

    # Inicializar bandera en session_state
    if "preguntar_alimentacion" not in st.session_state:
        st.session_state.preguntar_alimentacion = False
    if "hipoglucemia" not in st.session_state:
        st.session_state.hipoglucemia = False
    if "hiperglucemia" not in st.session_state:
        st.session_state.hiperglucemia = False
    if 'alimentos' not in st.session_state:
        st.session_state.alimentos = []
    if "suma_carbohidratos" not in st.session_state:
        st.session_state.suma_carbohidratos = 0

    # Botón para evaluar glucosa
    if st.button("Enviar nivel de glucosa"):
        st.session_state.glucosa_antes_de_comer = glucosa_antes_de_comer
        st.session_state.glucosa_despues_de_comer = glucosa_despues_de_comer

        if 100 <= glucosa_antes_de_comer <= 140 and 140 <= glucosa_despues_de_comer <= 180:
            st.success("El paciente está en un rango saludable de glucosa.")
            st.session_state.preguntar_alimentacion = False
            st.session_state.alimentos = []
            st.session_state.suma_carbohidratos = 0

        if glucosa_antes_de_comer < 100 or glucosa_despues_de_comer < 140:
            st.session_state.preguntar_alimentacion = True
            st.session_state.hipoglucemia = True
            st.session_state.hiperglucemia = False
            st.session_state.alimentos = []
            st.session_state.suma_carbohidratos = 0

        if glucosa_antes_de_comer > 140 or glucosa_despues_de_comer > 180:
            st.warning("El paciente podría estar en riesgo de hiperglucemia. Por favor, ingresa los alimentos consumidos.")
            st.session_state.preguntar_alimentacion = True
            st.session_state.hipoglucemia = False
            st.session_state.hiperglucemia = True
            st.session_state.alimentos = []
            st.session_state.suma_carbohidratos = 0

    # Preguntar por alimentación si corresponde
    if st.session_state.preguntar_alimentacion:
        st.markdown("---")

        alimento = st.selectbox('Selecciona un alimento', df['alimento'])
        cantidad = st.number_input(f'Cantidad ({df[df["alimento"] == alimento]["unidad"].values[0]})', min_value=0, max_value=1000, value=10)

        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button('Agregar alimento'):
                # Buscar si el alimento ya está en la lista
                encontrado = False

                for i, (al, cant) in enumerate(st.session_state.alimentos):
                    if al == alimento:
                        st.session_state.alimentos[i] = (al, cant + cantidad)
                        encontrado = True
                        break

                # Si no estaba, lo agregamos nuevo
                if not encontrado:
                    st.session_state.alimentos.append((alimento, cantidad))

        with col2:
            if st.button("Enviar alimentos"):
                if st.session_state.alimentos:
                    st.session_state.suma_carbohidratos = sum(df[df['alimento'] == alimento]['carbohidratos'].values[0] * (cantidad / df[df['alimento'] == alimento]['cantidad'].values[0]) for alimento, cantidad in st.session_state.alimentos)

                    st.session_state.preguntar_alimentacion = True

                else:
                    st.error("Por favor, agrega al menos un alimento.")
        
        with col3:
            if st.button("Limpiar lista de alimentos"):
                st.session_state.alimentos.clear()

                st.session_state.alimentos = []
                st.session_state.suma_carbohidratos = 0
                st.session_state.preguntar_alimentacion = True

        imprimir_alimentos(st.session_state.alimentos)

        if st.session_state.suma_carbohidratos > 0:
            st.write(f"Total de carbohidratos consumidos: {st.session_state.suma_carbohidratos:.2f} gramos")
            
            if st.session_state.hipoglucemia and st.session_state.suma_carbohidratos < 15:
                st.error("""
                         El paciente está en riesgo de hipoglucemia. Se recomienda consumir:
                         - 10 panditas
                         - Jugo de 125 ml
                         - Cocacola de 125 ml
                         - 6 galletas maría
                         - 7 winis
                         """)
                
                st.session_state.preguntar_alimentacion = True
            
            if st.session_state.hipoglucemia and st.session_state.suma_carbohidratos >= 15:
                st.error("""
                         El paciente está en riesgo de hipoglucemia. Se recomienda acudir al médico.
                         """)
                
                st.session_state.preguntar_alimentacion = True

            if st.session_state.hiperglucemia:
                st.error("""
                         El paciente está en riesgo de hiperglucemia. Se recomienda:
                         - Tomar muchos líquidos sin azúcar
                         - Medir cetonas en orina
                         Si no corrige, acudir al médico.
                         """)
                
                st.session_state.preguntar_alimentacion = True

    # Botón para volver
    if st.button("← Volver al menú"):
        st.session_state.page = 'home'
        st.session_state.mostrar_preguntas = False
        st.session_state.hipoglucemia = False
        st.session_state.hiperglucemia = False
        st.session_state.alimentos = []
        st.session_state.suma_carbohidratos = 0
        st.session_state.preguntar_alimentacion = False
        st.rerun()
