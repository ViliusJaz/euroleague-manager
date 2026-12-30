"""Bundles src/ into one offline file: ../index.html"""
import os
h=os.path.dirname(os.path.abspath(__file__));r=lambda n:open(os.path.join(h,n),encoding='utf8').read()
data=r('data.json').replace('</','<\\/')
js='\n'.join(r(f+'.js').replace("'use strict';",'') for f in('engine','gel','know','leagues','world','market','life','people','deals','college','plan','office','ui','ui2','rota','desk'))
open(os.path.join(h,'..','index.html'),'w',encoding='utf8').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>EuroLeague Manager</title><style>
{r('style.css')}</style></head><body><div id="app"></div><dialog id="dlg" aria-label="Details"></dialog><div id="toast" role="status"></div>
<script>const DATA={data};</script>
<script>(()=>{{'use strict';{js}
window.ELM={{get S(){{return S}},get V(){{return V}},get LIVE(){{return LIVE}},render,DO,VIEW,playDay,player,team,nego,simulate,roster,me,P,T,draftAuto}};}})();</script></body></html>''')
print('built',os.path.getsize(os.path.join(h,'..','index.html'))//1024,'KB')
