import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from src.model import train, simulate

st.set_page_config(page_title='Credit Risk Analyzer', page_icon='♡', layout='wide')
PINK = '#FF4695'
BG = '#120D14'

@st.cache_resource
def get_model():
    return train()


def style(fig):
    fig.update_layout(template='plotly_dark', paper_bgcolor=BG, plot_bgcolor=BG,
                      font_color='#F8DCEB', margin=dict(l=15,r=15,t=25,b=20))
    return fig

model, data, metrics = get_model()
st.title('♡ Credit Risk Analyzer')
st.caption('DATA SCIENCE / MACHINE LEARNING / CREDIT RISK')
st.info('Projeto educacional com dados 100% sintéticos. Não utilize informações reais nem os resultados para decisões de crédito.')
sim, evaluation, dataset = st.tabs(['Simulador', 'Avaliação do modelo', 'Base de dados'])
with sim:
    st.subheader('Simule um perfil fictício')
    left, right = st.columns([1,1])
    with left:
        income = st.slider('Renda mensal fictícia (R$)', 1500, 20000, 5000, 100)
        debt_pct = st.slider('Comprometimento da renda com dívidas (%)', 2, 85, 30)
        late = st.slider('Pagamentos em atraso (quantidade)', 0, 6, 1)
        debt = income * debt_pct / 100
        st.caption(f'Dívida mensal fictícia: R$ {debt:,.2f}')
    p = simulate(model, income, debt, late)
    with right:
        st.metric('Probabilidade estimada pelo modelo sintético', f'{p:.1%}')
        fig = go.Figure(go.Indicator(mode='gauge', value=p*100,
            gauge={'axis':{'range':[0,100]}, 'bar':{'color':PINK},
                   'steps':[{'range':[0,100],'color':'#432238'}]}))
        fig.update_layout(height=230)
        st.plotly_chart(style(fig), use_container_width=True)
    st.caption('A regressão logística estima a classe fictícia de inadimplência. Não representa um score bancário nem recomenda aprovação ou recusa.')
    st.markdown('**Como interpretar:** no mecanismo de geração da base, maior comprometimento de renda e mais atrasos aumentam a chance simulada. A renda isolada não entra no modelo; ela compõe a proporção de dívida.')
with evaluation:
    st.subheader('Desempenho em dados de teste')
    cols = st.columns(4)
    for col, key, label in zip(cols, ['accuracy','auc','precision','recall'], ['Acurácia','ROC-AUC','Precisão','Recall']):
        col.metric(label, f'{metrics[key]:.3f}')
    st.caption(f"Treino: 75%; teste: {metrics['test_n']} registros (25%); divisão estratificada; limiar didático de 0,50.")
    c1,c2=st.columns(2)
    with c1:
        st.markdown('**Curva ROC**')
        roc=go.Figure(go.Scatter(x=metrics['fpr'],y=metrics['tpr'],mode='lines',line=dict(color=PINK,width=3)))
        roc.add_scatter(x=[0,1],y=[0,1],mode='lines',line=dict(color='#b69aa9',dash='dash'),showlegend=False)
        roc.update_layout(xaxis_title='Taxa de falsos positivos',yaxis_title='Taxa de verdadeiros positivos',showlegend=False,height=340)
        st.plotly_chart(style(roc),use_container_width=True)
    with c2:
        st.markdown('**Matriz de confusão**')
        st.dataframe(pd.DataFrame(metrics['matrix'],index=['Real: 0','Real: 1'],columns=['Previsto: 0','Previsto: 1']),use_container_width=True)
        st.caption('0 = sem inadimplência fictícia; 1 = inadimplência fictícia.')
    st.warning('Essas métricas medem apenas a recuperação de padrões simulados; não demonstram desempenho em clientes reais.')
with dataset:
    st.subheader('Conheça os dados')
    st.metric('Registros sintéticos',len(data))
    st.metric('Inadimplência fictícia na base',f"{data['default'].mean():.1%}")
    st.dataframe(data.head(50),use_container_width=True)
    st.download_button('Baixar CSV sintético',data.to_csv(index=False).encode('utf-8'),'synthetic_credit.csv','text/csv')
    st.caption('Gerado localmente com NumPy e semente 42. Nenhuma base empresarial foi usada.')
