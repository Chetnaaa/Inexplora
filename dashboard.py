import streamlit as st
from engine import build, client

st.set_page_config(page_title='Inexplora',page_icon='🧭')
graph = st.cache_resource(build)()
st.caption('INEXPLORA   /   ENTERPRISE DEMO   ·   '+('OpenAI' if client else 'Local'))
st.title('Ask your workspace')
st.write('Search internal policies and explore all-time travel spending by team.')
with st.form('question'):
    q = st.text_input('Question','Show Sales spending and travel policy',max_chars=1000)
    run = st.form_submit_button('Ask Inexplora',type='primary')
if run and q.strip():
    with st.spinner('Checking sources…'):
        result = graph.invoke({'query':q})
    st.caption('Router → '+result['route'])
    st.write(result['answer'])
    if result.get('rows'):
        st.dataframe(result['rows'])
    for source in result.get('sources',[]):
        with st.expander(source['source']):
            st.text(source['excerpt'])
