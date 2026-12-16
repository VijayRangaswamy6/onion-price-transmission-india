const vm=require('vm'),fs=require('fs'),assert=require('assert');
class E{
 constructor(){this.children=[];this.nodes={};this.dataset={};this.clientWidth=310}
 querySelector(k){return this.nodes[k]??=new E()}
 querySelectorAll(k){if(k=='button')return this.children;return this.nodes[k]??=['Prices','Spread'].map(t=>Object.assign(new E(),{textContent:t}))}
 append(e){this.children.push(e)}
 setAttribute(k,v){this[k]=v}
}
const document=new E();document.createElement=()=>new E()
const html=fs.readFileSync('dashboard.html','utf8');
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document,window:{}})
let pages=document.querySelector('main').children;
assert.equal(pages.length,1);
let c=pages[0],read=()=>c.querySelector('.inspect').innerHTML
for(const market of ['West Bengal','Delhi']){
 c.querySelector('.market').onchange({target:{value:market}})
 c.querySelector('.year').onchange({target:{value:'2016'}})
 c.querySelector('input').oninput({target:{value:'0'}})
 assert(read().includes('no prior month'))
 c.querySelector('.year').onchange({target:{value:'2019'}})
 c.querySelector('input').oninput({target:{value:'0'}})
 assert(read().includes('Dec 2018'))
 c.querySelector('.year').onchange({target:{value:''}})
 let out=''
 for(let i=0;i<84;i++){c.querySelector('input').oninput({target:{value:i}});out+=read()}
 assert(out.includes('↑ +')&&out.includes('↓ −')&&!out.includes('NaN'))
}
console.log('Both markets, all months and year boundaries passed')


c.querySelector('.badge').onclick()
assert(c.querySelector('.finding').innerHTML.includes('0.913'))
c.querySelector('.spec').onchange({target:{value:'Retail lag'}})
assert(c.querySelector('.finding').innerHTML.includes('0.922'))
for (let w of [280,390,800,1060]){
 c.querySelector('.graph').clientWidth=w;
 for (const b of c.querySelectorAll('.seg button')){
 b.onclick()
 const chart=c.querySelector('.graph').innerHTML
 assert(!chart.includes('NaN'))
 assert.equal(chart.match(/polyline/g).length,b.textContent==='Prices'?2:1)
 }}
console.log('Reset, model selection and series checks passed')
