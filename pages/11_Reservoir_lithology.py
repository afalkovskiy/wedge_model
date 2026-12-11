import streamlit as st
from streamlit.components.v1 import html
import pandas as pd

st.set_page_config(layout="wide")

# Define your data
# data = {
#     'Lithology': ['Shale', 'Sandstone', 'Limestone', 'Dolomite', 'Salt', 'Basement'],
#     'Density (g/cc)': [2.3, 2.6, 2.7, 2.75, 2.2, 2.8],
#     'P-wave velocity (km/s)': [3.6, 2.6, 2.7, 2.75, 4.5, 2.8]
# }
# df = pd.DataFrame(data)

# lithology dictionaries for different rock types
shale = {'name':'Shale', 'rho':2.3, 'v':3.6, 'color':'#bebebe', 'hatch':'--'}
# sandstone = {'name':'Sandstone', 'rho':2.6, 'v':5.0, 'color':'#ffff00', "hatch": "o"}
# # sandstone = {'name':'Sandstone', 'rho':2.6, 'v':5.0, 'color':'green', "hatch": ".."}
# limestone = {'name': 'Limestone', 'rho':2.7, 'v':6.0, 'color':'#3891f0', "hatch": "+"}
# dolomite = {'name': 'Dolomite', 'rho':2.75, 'v':6.7, 'color':'#8080ff', "hatch": "-/"}
# salt = {'name': 'Salt', 'rho':2.2, 'v':4.5, 'color':'#7ddfbe', "hatch": "++"}
# basement = {'name': 'Basement', 'rho':2.8, 'v':6.8, 'color':'#ef138a', "hatch": "-|"}

# all_lith = [shale, limestone, sandstone, dolomite, salt, basement]


sandstone = {'name':'Reservoir sansdtone', 'rho':2.35, 'v':3.5, 'color':'#ffff00', "hatch": "."}
sandstone2 = {'name':'Tight sansdtone', 'rho':2.55, 'v':5.0, 'color':'#796d5f', "hatch": ".."}
sandstone3 = {'name':'Porous sansdtone', 'rho':2.15, 'v':2.8, 'color':'#C69C74', "hatch": "o"}
limestone = {'name': 'Limestone', 'rho':2.60, 'v':5.0, 'color':'#3891f0', "hatch": "+"}
dolomite = {'name': 'Dolomite', 'rho':2.75, 'v':5.8, 'color':'#8080ff', "hatch": "-/"}
shale = {'name':'Shale', 'rho':2.45, 'v':3.0, 'color':'#bebebe', 'hatch':'--'}

all_lith = [sandstone, sandstone2, sandstone3, limestone, dolomite, shale] 



columns = ['Lithology', 'Density (g/cc)', 'Vp (km/s)']

rows = []
for lith in all_lith:
    rows.append([lith['name'], lith['rho'], lith['v']])

df2 = pd.DataFrame(rows, columns=columns)


st.title('Wavelets with Wedge Model v.3')
url = "https://www.rmseismic.com"


# Display a static table
st.subheader("Lithology parameters for reservoir initial modelling")
st.table(df2)

# fill columns names
columns2 = ['upper layer ↓ / lower layer →']
rows2 = []

for lith_i in all_lith:
  columns2.append(lith_i['name'])


# fill df
for lith_i in all_lith:

  row_i = []
  row_i.append(lith_i['name'])  
  z1 = lith_i['rho']*lith_i['v']

  for lith_j in all_lith:
    # row_i.append(0.125)
    z2 = lith_j['rho']*lith_j['v']
    rij = (z2 - z1)/(z2 + z1)
    # row_i.append(rij)
    row_i.append( f"{rij:.2f}" )

  print("row_i", row_i)


  rows2.append(row_i)
       
                

df3 = pd.DataFrame(rows2, columns=columns2)

st.subheader("Reflection coefficients at the boundary between two layers")
st.table(df3)



url1 = "https://www.rmseismic.com/lasviewer.html"

st.write("")
st.write("A.F., December 2026")
st.write("RM Seismic Software  \n [rmseismic.com](%s)" % url1)


google_js = """
<!-- Google tag (gtag.js) --><script async src="https://www.googletagmanager.com/gtag/js?id=G-VBX865DFKL"></script><script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'G-VBX865DFKL');
</script>
"""

#html1 = f"{google_js}"
 
