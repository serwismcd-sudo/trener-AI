const {Resvg}=require('@resvg/resvg-js');const fs=require('fs');
const [,, inp,out,w]=process.argv;
const r=new Resvg(fs.readFileSync(inp,'utf8'),{fitTo:{mode:'width',value:+w},font:{loadSystemFonts:true,defaultFontFamily:'Inter'}});
fs.writeFileSync(out,r.render().asPng());
