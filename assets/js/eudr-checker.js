/* EU Deforestation Checker for Northern Ireland. Rules as at 21 December 2026.
   Product rows: [commodity, code, name, status, flags, search words, note]
   status: in = covered now; 2027 = covered from 30 Dec 2027; gone = removed from the list; out = never listed
   flags: t = was covered by the old EU Timber Regulation, so no extra time for small firms */
(function(root){
'use strict';
var P=[
['Cattle','ex 0102','Live cattle','in','','cow bull calf store finished livestock farm',''],
['Cattle','ex 0201','Beef, fresh or chilled','in','','meat steak mince butcher',''],
['Cattle','ex 0202','Beef, frozen','in','','meat',''],
['Cattle','ex 0206 10','Beef offal, fresh or chilled','in','','liver kidney',''],
['Cattle','ex 0206 22, 0206 29','Beef offal, frozen (not tongues)','in','','liver kidney',''],
['Cattle','ex 0206 21 00','Frozen cattle tongues','2027','','ox tongue offal',''],
['Cattle','ex 1602 50','Prepared or preserved beef','in','','corned beef burger canned cooked meat',''],
['Cattle','ex 4101, 4104, 4107','Cattle hides, skins and leather','gone','','leather hide skin tannery upholstery','Removed by Delegated Regulation (EU) 2026/2102 from 18 September 2026.'],
['Cocoa','1801','Cocoa beans','in','','cacao chocolate',''],
['Cocoa','1802','Cocoa shells, husks and skins','in','','mulch cacao','Material that is legally waste is excluded.'],
['Cocoa','1803','Cocoa paste','in','','liquor mass',''],
['Cocoa','1804','Cocoa butter, fat and oil','in','','',''],
['Cocoa','1805','Cocoa powder, unsweetened','in','','baking',''],
['Cocoa','1806','Chocolate and other food containing cocoa','in','','confectionery sweets spread drinking hot chocolate bar',''],
['Coffee','0901','Coffee beans and ground coffee','in','','roasted cafe pods decaf',''],
['Coffee','2101 11 00','Instant coffee, extracts and concentrates','2027','','soluble instant',''],
['Oil palm','ex 1207 10','Palm nuts and kernels','in','','',''],
['Oil palm','ex 1511','Palm oil','in','','cooking frying oil olein stearin',''],
['Oil palm','ex 1513 21, 1513 29','Palm kernel oil','in','','',''],
['Oil palm','ex 2306 60','Palm kernel meal or expeller','in','','feed pke animal cattle',''],
['Oil palm','ex 2905 45, 2915 70, 2915 90','Palm-based glycerol and fatty acids','in','','chemical palmitic stearic glycerine','Products used to make medicines are excluded.'],
['Oil palm','ex 3823','Palm-based industrial fatty acids and alcohols','in','','chemical oleochemical stearic oleic','Several lines exclude products used to make medicines.'],
['Oil palm','ex 3401 11, 3401 20','Soap made with palm oil','2027','','toiletries hygiene bar',''],
['Oil palm','ex 1516, 1518, 1520, 2905, 2915 39, 2916, 2921, 2923, 2924, 3824, 3907','Other palm-based derivatives added in 2026','2027','','hydrogenated fat glycerol chemical surfactant',''],
['Rubber','ex 4001','Natural rubber, raw','in','','latex',''],
['Rubber','ex 4005, 4006','Compounded and unvulcanised natural rubber','in','','',''],
['Rubber','ex 4007, 4008','Vulcanised rubber thread, sheet, strip and profile','in','','seal gasket',''],
['Rubber','ex 4011','New tyres','in','','car truck tractor tire',''],
['Rubber','ex 4012 90 30','Tyre treads','in','','retread',''],
['Rubber','ex 4012 (other)','Retreaded and used tyres','gone','','tire second hand','Removed by Delegated Regulation (EU) 2026/2102 from 18 September 2026.'],
['Rubber','ex 4013','Inner tubes','in','','bicycle tyre',''],
['Rubber','ex 4015','Rubber gloves and clothing','in','','latex ppe medical',''],
['Rubber','ex 4017','Hard rubber and articles of it','in','','ebonite',''],
['Rubber','ex 4010, 4016','Conveyor belts, mats and other rubber articles','gone','','belt mat gasket seal quarry','Removed by Delegated Regulation (EU) 2026/2102 from 18 September 2026.'],
['Soya','1201 90 00','Soya beans (not for sowing)','in','','soy feed',''],
['Soya','1201 10 00','Soya seed for sowing','gone','','soy','Taken out of scope by Delegated Regulation (EU) 2026/2102.'],
['Soya','1208 10','Soya flour and meal','in','','soy feed',''],
['Soya','1507','Soya oil','in','','soy cooking vegetable oil',''],
['Soya','2304','Soya bean meal (oilcake)','in','','soy feed animal protein',''],
['Wood','ex 4401','Firewood, chips, pellets and sawdust','in','t','fuel wood biomass logs',''],
['Wood','ex 4402','Charcoal','in','','barbecue bbq',''],
['Wood','ex 4403','Logs and rough timber','in','t','roundwood tree felling poles',''],
['Wood','ex 4404','Stakes, split poles and hoopwood','in','','fencing fence',''],
['Wood','ex 4405','Wood wool and wood flour','in','','',''],
['Wood','ex 4406','Railway sleepers','in','t','',''],
['Wood','ex 4407','Sawn timber','in','t','lumber planks joists c16 c24 construction',''],
['Wood','ex 4408','Veneer','in','t','',''],
['Wood','ex 4409','Mouldings, skirting, flooring strips and decking','in','t','architrave tongue groove',''],
['Wood','ex 4410','Chipboard and OSB','in','t','particle board panel',''],
['Wood','ex 4411','Fibreboard and MDF','in','t','panel hardboard',''],
['Wood','ex 4412','Plywood and laminated wood','in','t','panel lvl',''],
['Wood','ex 4413','Densified wood','in','t','',''],
['Wood','ex 4414','Picture and mirror frames','in','t','',''],
['Wood','ex 4415','Pallets, crates, cases and cable drums','in','t','packaging box','Covered when sold as a product; not when only carrying other goods.'],
['Wood','ex 4416','Casks, barrels and vats','in','t','whiskey whisky distillery cooper','Barrels used only as packaging for another product are excluded.'],
['Wood','ex 4417','Wooden tools, handles and brooms','in','','hurley brush',''],
['Wood','ex 4418','Doors, windows, stairs, trusses and joinery','in','t','builders carpentry glulam clt kitchen worktop',''],
['Wood','ex 4419','Wooden tableware and kitchenware','in','','chopping board spoon chopsticks',''],
['Wood','ex 4420','Wooden ornaments, boxes and marquetry','in','','craft gift jewellery',''],
['Wood','ex 4421','Other articles of wood','in','','hanger coffin clothes peg',''],
['Wood','ex Chapter 47','Wood pulp','in','t','paper','Bamboo and recovered material are excluded.'],
['Wood','ex Chapter 48','Paper, board, cartons and paper packaging','in','t','cardboard box bag tissue toilet roll stationery label 4819 4820 4818','Bamboo and recovered material are excluded. Packaging that only carries other goods is not covered.'],
['Wood','ex 4900','Books, newspapers and printed matter','gone','','print printer magazine leaflet brochure 49','Removed by Regulation (EU) 2025/2650 in December 2025.'],
['Wood','ex 9401','Wooden chairs and seats','in','','furniture sofa stool bench chair','Only the listed wooden-seat lines. Vehicle and aircraft seats were taken out in September 2026.'],
['Wood','ex 9403','Wooden furniture: office, kitchen, bedroom, other','in','t','table desk wardrobe cabinet bed',''],
['Wood','ex 9406 10','Prefabricated wooden buildings','in','t','shed log cabin timber frame house modular',''],
['Not listed','2309','Compound animal feed','out','','mixed ration pellets pig poultry cattle soya','Compound feed is not listed, but the soya meal and palm kernel used to make it are.'],
['Not listed','0401 to 0406','Milk, butter and cheese','out','','dairy cream yoghurt','Dairy is not listed, although live cattle are.'],
['Not listed','0203, 0204, 0207','Pork, lamb and poultry','out','','pig sheep chicken meat','Only cattle products are listed. The soya fed to pigs and poultry is caught when first placed on the market.'],
['Not listed','','Bamboo and rattan products','out','','furniture cane',''],
['Not listed','','Synthetic rubber products','out','','neoprene nitrile','Only natural rubber from Hevea brasiliensis counts.']
];
var ROUTES=[
['gb-in','I am in NI and buy from Great Britain for my business'],
['row-in','I am in NI and import from outside the UK and EU'],
['eu-in','I am in NI and buy from Ireland or elsewhere in the EU'],
['ni-made','I produce it in NI and am the first to sell it'],
['ni-buy','I buy it in NI from someone who has already placed it on the market'],
['gb-b2b','I am in GB and sell to businesses in NI'],
['gb-b2c','I am in GB and sell direct to consumers in NI'],
['return','It was on the NI or EU market before, and is coming back into NI'],
['ni-gb','I am in NI and sell to Great Britain'],
['exp-new','I export from NI outside the UK and EU: goods not yet placed on the market'],
['exp-old','I export from NI outside the UK and EU: goods already placed on the NI or EU market']
];
var HIGH=['Belarus','Myanmar','North Korea','Russia'];
var STD=['Angola','Argentina','Belize','Benin','Bolivia','Botswana','Brazil','Burkina Faso','Cambodia','Cameroon','Chad','Colombia',"Côte d'Ivoire",'Democratic Republic of the Congo','Ecuador','El Salvador','Equatorial Guinea','Eritrea','Ethiopia','Gambia','Guatemala','Guinea','Guinea-Bissau','Haiti','Honduras','Indonesia','Israel','Liberia','Malawi','Malaysia','Mauritania','Mexico','Mozambique','Namibia','Nicaragua','Niger','Nigeria','Pakistan','Panama','Paraguay','Peru','Senegal','Sierra Leone','Somalia','Sudan','Tanzania','Uganda','Venezuela','Zambia','Zimbabwe'];
var LOW=['Afghanistan','Albania','Algeria','Andorra','Antigua and Barbuda','Armenia','Australia','Austria','Azerbaijan','Bahamas','Bahrain','Bangladesh','Barbados','Belgium','Bhutan','Bosnia and Herzegovina','Brunei','Bulgaria','Burundi','Cabo Verde','Canada','Central African Republic','Chile','China','Comoros','Congo (Republic of the)','Costa Rica','Croatia','Cuba','Cyprus','Czechia','Denmark','Djibouti','Dominica','Dominican Republic','Egypt','Estonia','Eswatini','Fiji','Finland','France','Gabon','Georgia','Germany','Ghana','Greece','Grenada','Guyana','Hungary','Iceland','India','Iran','Iraq','Ireland','Italy','Jamaica','Japan','Jordan','Kazakhstan','Kenya','Kiribati','Kuwait','Kyrgyzstan','Laos','Latvia','Lebanon','Lesotho','Libya','Liechtenstein','Lithuania','Luxembourg','Madagascar','Maldives','Mali','Malta','Marshall Islands','Mauritius','Micronesia','Moldova','Monaco','Mongolia','Montenegro','Morocco','Nauru','Nepal','Netherlands','New Zealand','North Macedonia','Norway','Oman','Palau','Palestine','Papua New Guinea','Philippines','Poland','Portugal','Qatar','Romania','Rwanda','Saint Kitts and Nevis','Saint Lucia','Saint Vincent and the Grenadines','Samoa','San Marino','Sao Tome and Principe','Saudi Arabia','Serbia','Seychelles','Singapore','Slovakia','Slovenia','Solomon Islands','South Africa','South Korea','South Sudan','Spain','Sri Lanka','Suriname','Sweden','Switzerland','Syria','Tajikistan','Thailand','Timor-Leste','Togo','Tonga','Trinidad and Tobago','Tunisia','Turkey','Turkmenistan','Tuvalu','Ukraine','United Arab Emirates','United Kingdom','United States','Uruguay','Uzbekistan','Vanuatu','Vietnam','Yemen'];

var D26='30 December 2026',DJ='30 June 2027',D27='30 December 2027';
function risk(c){return HIGH.indexOf(c)>-1?'high':STD.indexOf(c)>-1?'standard':LOW.indexOf(c)>-1?'low':''}

/* a = {p:row, ex, route, own, size, est, country, old} */
function decide(a){
 var p=a.p,wood=p[4]==='t',cattle=p[0]==='Cattle',r=risk(a.country),o={todo:[],notes:[],kind:'yes',role:'',date:'',iso:'',enf:'',letter:false,risk:r};
 function no(t,why){o.kind='no';o.title=t;o.why=why;return o}
 if(p[3]==='out')return no('Not covered',p[6]||'This product is not on the EUDR list.');
 if(p[3]==='gone')return no('No longer covered',p[6]);
 if(a.ex==='recycled')return no('Not covered','Recycled and second-hand material, and goods at the end of their life, are outside the rules. Keep evidence: any new material mixed in brings the product back in.');
 if(a.ex==='packing')return no('Not covered','Packaging that only supports, protects or carries another product is outside the rules. The same box or pallet sold as a product in its own right is covered.');
 if(a.ex==='sample')return no('Not covered','Samples of negligible value, and goods used up in testing, are outside the rules.');
 if(a.ex==='personal')return no('Not covered','Someone buying for their own private use has no duties. If you ordered from a business outside NI, the seller is responsible.');
 if(a.route==='ni-gb')return no('Nothing to do for this movement','Goods moving from Northern Ireland to Great Britain do not need to meet EUDR requirements. If you also sell the same goods in NI or the EU, check that sale separately. Great Britain is consulting on its own rules until 17 January 2027.');
 o.enf=(p[0]==='Wood'||p[0]==='Rubber')?'OPSS (opss.enquiries@businessandtrade.gov.uk)':'DAERA (daeraeudrqueries@daera-ni.gov.uk)';
 if(a.old==='yes'){
  if(wood){o.title='The old timber rules apply instead';o.kind='later';o.role='Due diligence under the EU Timber Regulation';o.date='Until 31 December 2029';
   o.why='Timber harvested before 29 June 2023 stays under the EU Timber Regulation if placed on the NI market from 30 December 2026. From 31 December 2029 it must meet the EUDR.';
   o.todo=['Keep records that prove when the timber was produced. Without them, treat the goods as covered by the EUDR.','Carry on with your existing timber due diligence: legality of harvest, risk assessment and mitigation.','If the goods contain any newer timber, that part must meet the EUDR.'];
   o.notes=['GOV.UK’s two pages give the end date as 30 and 31 December 2029. The Regulation says 31 December.'];return o}
  return no('Not covered',cattle?'Cattle born before 29 June 2023, and products from them, are outside the rules. Keep the birth records.':'Goods produced before 29 June 2023 are outside the rules. Keep evidence of the production date.');
 }
 var small=a.size==='small',late=small&&!wood&&a.est==='yes'&&p[3]==='in';
 if(p[3]==='2027'){o.date=D27;o.iso='2027-12-30';o.why='This product was added to the list in September 2026. Every firm, whatever its size, has until 30 December 2027.'}
 else if(late){o.date=DJ;o.iso='2027-06-30';o.why='Micro and small firms set up by 31 December 2024 have until 30 June 2027 for this product.'}
 else{o.date=D26;o.iso='2026-12-30';
  o.why=!small?'Medium and large firms must comply from 30 December 2026.':wood?'This product was already under the EU Timber Regulation, so small firms get no extra time.':'The extra six months is only for micro and small firms set up by 31 December 2024 (Article 38(3)).'}
 var role;
 if(a.route==='eu-in'||a.route==='ni-buy'||a.route==='return'||a.route==='exp-old')role='down';
 else if(a.route==='gb-b2b')role='supplier';
 else if((a.route==='ni-made'||a.route==='exp-new')&&a.own==='yes'&&small&&r==='low')role='mspo';
 else role='op';
 var lateNow=o.date!==D26;
 if(role==='op'){
  o.role='Operator';o.title='Covered: you are the operator';o.letter=a.own!=='yes';
  o.todo=['Collect the facts: product description and code, quantity in kilograms, country of production, supplier and customer details, and evidence that it was legally produced on land not deforested after 31 December 2020.'+(p[0]==='Wood'?' For wood, add the common and scientific name of the species.':''),
   cattle?'Get a location for every place the cattle were kept. One GPS point for each is enough.':'Get the location of every plot: one GPS point for plots under 4 hectares, a mapped boundary for plots of 4 hectares or more.'];
  if(r==='low')o.todo.push('Low-risk country: you can skip the risk assessment and mitigation if you are satisfied the goods have not been mixed with goods from riskier countries. You still need the facts, the location and the statement.');
  else o.todo.push('Carry out and record a risk assessment. If the risk is more than negligible, reduce it before you trade: more documents, an independent survey or an audit.'+(r==='high'?' Goods from high-risk countries face the most checks: at least 9% of operators a year. For Russia, Belarus, Myanmar and North Korea, check sanctions first.':''));
  o.todo.push('Register in the EU Information System now, then file a due diligence statement before the goods are placed on the market or exported.');
  o.todo.push('Pass the reference number to your business customer'+(a.route==='gb-in'||a.route==='row-in'?', and put it on the customs declaration or the internal market movement information. UKIMS and the Trader Support Service can still be used.':a.route==='gb-b2c'?' or, for consumers, give it to your authorised carrier under the UK Carrier Scheme.':a.route==='exp-new'?' and put it on the export declaration.':'.'));
  o.todo.push('Keep everything for five years and review your system every year.'+(a.size==='large'?' As a large firm you must also publish an annual report on it.':''));
  if(a.route==='ni-made'&&a.own!=='yes')o.notes.push('If you made this from materials that already carry a statement or declaration, you are a downstream operator instead. Choose “I buy it in NI from someone who has already placed it on the market”.');
  if((a.route==='ni-made'||a.route==='exp-new')&&a.own==='yes'&&!small)o.notes.push('Larger producers can still use the one-off declaration if the part of the business that deals with these goods is within the small-firm limits. Check with '+(o.enf.split(' ')[0])+'.');
  if(a.route==='gb-in')o.notes.push('Whoever brings the goods into NI and first supplies them is the operator, usually the importer. If your GB supplier sells you goods already in NI, the supplier may be the operator. Settle it in writing.');
 }else if(role==='mspo'){
  o.role='Micro or small primary operator';o.title='Covered: one simplified declaration';
  o.todo=['Register in the EU Information System and make a one-off simplified declaration. You do not file a statement for each sale.','Have ready: your name and address, the product and commodity code, an estimated yearly quantity, and the location. A postal address will do in place of GPS points.'+(cattle?' List every place the cattle are kept.':''),'Give the declaration identifier to your buyer.','Update the declaration if anything significant changes, and keep your records for five years.'];
  if(cattle)o.notes.push('If you feed soya or palm kernel, keep the invoices and any supplier assurance. The feed should be deforestation-free, but you do not need its GPS location.');
  o.notes.push('In the Republic, the Department of Agriculture announced on 18 December 2026 that it will file this for forest owners. I have found no equivalent offer from DAERA or OPSS, so assume you must do it yourself.');
 }else if(role==='down'){
  o.role=a.route==='exp-old'?'Downstream operator':'Downstream operator or trader';o.title='Covered: you keep records, you do not file';
  o.todo=['Keep the name and contact details of the business that supplied you and of each business you supply.','If your supplier is the operator, get the statement reference or declaration identifier and keep it with your records.','Keep the records for five years and show them if '+(o.enf.split(' ')[0])+' asks.'];
  if(!small&&a.size!=='medium')o.todo.push('As a firm above SME size, register in the EU Information System. If you receive a substantiated concern about the goods, check that due diligence was done before you sell.');
  if(a.route==='eu-in')o.notes.push('This assumes the goods were already placed on the EU market. If they only passed through Ireland on the way to you, you are the first to place them and you are the operator.');
  if(a.route==='return')o.todo.push('Give the original reference number or, if you never received one, the conventional reference number in the declaration. Keep proof that the goods were on the NI or EU market before.');
  if(a.route==='exp-old')o.todo.push('At export, use the dedicated TARIC certificate code for downstream operators instead of a reference number.');
  if(a.route==='ni-buy'||a.route==='eu-in')o.notes.push('You may meet goods with no reference number: stock placed on the market before the start date, or goods first sold by a small firm before its later date, is exempt if the seller can prove it.');
 }else{
  o.role='Supplier to an NI operator';o.title='Covered: your NI customer needs your data';
  o.why+=' The date that matters is your customer’s, and a larger customer may start sooner.';
  o.todo=['Your NI customer is usually the operator and must file before the goods move. They cannot do it without your facts.','Prepare for each product: commodity code, quantity in kilograms, country of production, plot locations and evidence of legal production.','Mark clearly which of your lines are EUDR-ready.','Agree in writing who is the importer and who files. If you import the goods into NI yourself and sell them there, you are the operator.'];
 }
 if(p[6])o.notes.push(p[6]);
 if(wood===false&&p[0]==='Wood'&&late)o.notes.push('Most timber lines have no extra time for small firms. This one does because the old EU Timber Regulation did not cover it.');
 if(!r&&a.country)o.notes.push('Country not recognised.');
 return o;
}
function letter(p){return 'Subject: EU Deforestation Regulation: information we need for '+p[2].toLowerCase()+'\n\nHello,\n\nWe buy '+p[2].toLowerCase()+' (commodity code '+p[1]+') from you for sale in Northern Ireland, where the EU Deforestation Regulation (EU) 2023/1115 applies. Please send us the following for each product line:\n\n1. Full commodity code, trade name and quantity in kilograms.\n2. Country, and region if known, where the '+({Cattle:'cattle were raised',Wood:'trees were felled, with the common and scientific name of each species'}[p[0]]||'crop was grown')+'.\n3. '+(p[0]==='Cattle'?'The location of every place the cattle were kept, as latitude and longitude to six decimal places.':'The location of every plot, as latitude and longitude to six decimal places, with a mapped boundary for plots of 4 hectares or more.')+'\n4. The date or period of production.\n5. Evidence that the goods were produced legally and on land not deforested after 31 December 2020.\n6. The due diligence statement reference number or declaration identifier, if the goods have already been placed on the EU or Northern Ireland market.\n\nPlease also confirm whether these goods have been mixed with goods of unknown origin.\n\nThank you,\n'}
var api={P:P,ROUTES:ROUTES,HIGH:HIGH,STD:STD,LOW:LOW,decide:decide,risk:risk,letter:letter};
if(typeof module!=='undefined'&&module.exports){module.exports=api;return}

var $=function(i){return document.getElementById(i)},f=$('f'),sel=-1;
function e(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}
function val(n){var x=f.querySelector('input[name="'+n+'"]:checked');return x?x.value:''}
function draw(){
 var q=$('q').value.trim().toLowerCase(),sq=q.replace(/\s+/g,''),n=0,h='';
 P.forEach(function(p,i){
  var hay=(p[0]+' '+p[2]+' '+p[5]).toLowerCase(),codes=(p[1]+' '+p[5]).replace(/\s+/g,'');
  var hit=!q||q.split(/\s+/).every(function(w){return hay.indexOf(w)>-1||(w.length>3&&/s$/.test(w)&&hay.indexOf(w.slice(0,-1))>-1)||(w.length>4&&/(x|ch|sh|s)es$/.test(w)&&hay.indexOf(w.slice(0,-2))>-1)})||(/^\d{2,}$/.test(sq)&&(codes.indexOf(sq)>-1||(sq.length>4&&codes.indexOf(sq.slice(0,4))>-1)));
  if(hit||i===sel){n++;h+='<li><label><input type="radio" name="p" value="'+i+'"'+(i===sel?' checked':'')+'><span>'+e(p[2])+'<span class="code">'+e(p[0]+(p[1]?' · '+p[1]:''))+'</span></span></label></li>'}
 });
 $('list').innerHTML=h||'<li class="none">No match. Goods that are not on the EU list are not covered, but check your commodity code against the official list.</li>';
 $('count').textContent=q?n+(n===1?' match':' matches'):'';
}
function sync(){var r=val('route');$('prod').hidden=!(r==='ni-made'||r==='exp-new');$('est').hidden=val('size')!=='small'}
$('routes').innerHTML=ROUTES.map(function(r){return '<label><input type="radio" name="route" value="'+r[0]+'"><span>'+e(r[1])+'</span></label>'}).join('');
$('ctry').innerHTML='<option value="">Choose a country</option>'+HIGH.concat(STD,LOW).sort(function(a,b){return a.localeCompare(b,'en')}).map(function(c){return '<option>'+e(c)+'</option>'}).join('');
$('q').addEventListener('input',draw);
$('list').addEventListener('change',function(ev){sel=+ev.target.value});
f.addEventListener('change',sync);
f.addEventListener('reset',function(){setTimeout(function(){sel=-1;$('res').innerHTML='';$('err').textContent='';draw();sync()},0)});
f.addEventListener('submit',function(ev){
 ev.preventDefault();
 var m=[];if(sel<0)m.push('a product');if(!val('route'))m.push('a route');
 var p=P[sel],skip=p&&(p[3]==='out'||p[3]==='gone'||val('ex')!=='none'||val('route')==='ni-gb');
 if(!skip&&!$('ctry').value)m.push('a country');
 if(skip&&sel>=0)m=[];
 if(m.length){$('err').textContent='Please choose '+m.join(', ').replace(/, ([^,]*)$/,' and $1')+'.';return}
 $('err').textContent='';
 var o=decide({p:p,ex:val('ex'),route:val('route'),own:val('own'),size:val('size'),est:val('est'),country:$('ctry').value,old:val('old')});
 var days=o.iso?Math.ceil((Date.parse(o.iso+'T00:00:00Z')-Date.now())/864e5):null;
 var h='<section class="verdict '+(o.kind==='no'?'no':o.kind==='later'||o.iso&&o.iso!=='2026-12-30'?'later':'')+'"><p class="small">'+e(p[2])+(p[1]?' · '+e(p[1]):'')+'</p><h2>'+e(o.title)+'</h2><p>'+e(o.why)+'</p>';
 if(o.kind!=='no')h+='<dl class="facts"><div><dt>Your role</dt><dd>'+e(o.role)+'</dd></div><div><dt>'+(o.iso?'Applies from':'Applies')+'</dt><dd>'+e(o.date)+(days>0?' ('+days+(days===1?' day':' days')+' away)':'')+'</dd></div><div><dt>Who enforces it</dt><dd>'+e(o.enf)+'</dd></div>'+(o.risk?'<div><dt>Country risk</dt><dd>'+e($('ctry').value)+': '+o.risk+'</dd></div>':'')+'</dl>';
 h+='</section>';
 if(o.todo.length)h+='<h2>What to do</h2><ol class="todo">'+o.todo.map(function(t){return '<li>'+e(t)+'</li>'}).join('')+'</ol>';
 if(o.notes.length)h+='<div class="box"><h3>Worth knowing</h3><ul class="todo">'+o.notes.map(function(t){return '<li>'+e(t)+'</li>'}).join('')+'</ul></div>';
 if(o.kind==='yes'&&o.role!=='Supplier to an NI operator')h+='<p class="noprint">Register or file: <a href="https://eudr.webcloud.ec.europa.eu/tracesnt/login" rel="noopener">EU Information System</a>. Practise first on the <a href="https://acceptance.eudr.webcloud.ec.europa.eu/tracesnt/login" rel="noopener">test system</a>.</p>';
 if(o.letter)h+='<div class="box noprint"><h3><label for="lt">Request to send your supplier</label></h3><textarea id="lt">'+e(letter(p))+'</textarea><p style="margin:10px 0 0"><button type="button" class="alt" id="cp">Copy the request</button> <span id="cps" role="status"></span></p></div>';
 h+='<div class="btns" style="margin-top:20px"><button type="button" class="alt" id="pr">Print this result</button></div><p class="noprint">Not sure which role is yours? <a href="/book/">Book a free first call</a>.</p>';
 var res=$('res');res.innerHTML=h;res.focus({preventScroll:true});res.scrollIntoView({block:'start'});
 $('pr').onclick=function(){print()};
 if($('cp'))$('cp').onclick=function(){var t=$('lt');t.select();var ok=function(){$('cps').textContent='Copied.'};if(navigator.clipboard)navigator.clipboard.writeText(t.value).then(ok,function(){$('cps').textContent='Press Ctrl or Cmd and C to copy.'});else{document.execCommand('copy');ok()}};
});
draw();sync();
})(this);
