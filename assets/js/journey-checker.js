/* Common Travel Area Journey Checker. Rules as at 23 December 2026.
   check(a) is pure and returns a list of answers; the page code below it only draws them.
   a = {from, to, mode, who, visa, ref, owner, items}
   places: GB, NI, IE, IM (Isle of Man), JE (Jersey), GG (Guernsey)
   status: ok = nothing special, do = something to arrange first, no = not allowed, ask = official pages are silent or unclear */
(function(root){
'use strict';
var PLACE={GB:'Great Britain',NI:'Northern Ireland',IE:'the Republic of Ireland',IM:'the Isle of Man',JE:'Jersey',GG:'Guernsey'};
var ISL={IM:1,JE:1,GG:1};

/* Sources: [title, address, date shown on the page or date read] */
var S={
ukcta:['GOV.UK: travelling to the UK from Ireland or the islands','https://www.gov.uk/guidance/travelling-between-the-uk-and-ireland-isle-of-man-guernsey-or-jersey','updated 1 January 2026'],
staff:['Home Office: Common Travel Area staff guidance, version 17','https://assets.publishing.service.gov.uk/media/69d5237e85ac94fabd46252c/Common_travel_area.pdf','15 December 2026'],
si:['Legislation: SI 2026/1344, arrivals from Ireland without an ETA','https://www.legislation.gov.uk/uksi/2026/1344/made','in force 5 January 2027'],
eta:['GOV.UK: electronic travel authorisation (ETA)','https://www.gov.uk/eta','read 23 December 2026'],
etaie:['GOV.UK: when you do not need an ETA, including if you live in Ireland','https://www.gov.uk/eta/when-not-need-eta','read 23 December 2026'],
ukvisa:['GOV.UK: check if you need a UK visa or ETA','https://www.gov.uk/check-uk-visa','read 23 December 2026'],
carr:['Home Office: UK visa requirements, for refugee travel documents','https://assets.publishing.service.gov.uk/media/6a708e7f2d9e185c82e5b444/UK_Visa_requirements_August_2026.pdf','August 2026'],
fcdo:['GOV.UK: Ireland entry requirements for British citizens','https://www.gov.uk/foreign-travel-advice/ireland/entry-requirements','read 23 December 2026'],
taoi:['Irish Government: travelling and visiting','https://www.gov.ie/en/department-of-the-taoiseach/publications/travelling-and-visiting/','read 23 December 2026'],
act:['Ireland: Immigration Act 2004, section 4 (revised)','https://revisedacts.lawreform.ie/eli/2004/act/1/section/4/revised/en/html','read 23 December 2026'],
civisa:['Citizens Information (Ireland): who needs an Irish visa','https://www.citizensinformation.ie/en/moving-country/visas-for-ireland/visa-requirements-for-entering-ireland/','read 23 December 2026'],
ciperm:['Citizens Information (Ireland): permission to enter Ireland','https://www.citizensinformation.ie/en/moving-country/visas-for-ireland/permission-to-land-in-ireland/','read 23 December 2026'],
waiver:['Irish Immigration: Short Stay Visa Waiver Programme','https://www.irishimmigration.ie/wp-content/uploads/2026/10/Irish-Short-Stay-Visa-Waiver-Programme-October-2026.pdf','October 2026'],
nid:['nidirect: asylum seekers and refugees','https://www.nidirect.gov.uk/articles/asylum-seekers-and-refugees-applying-asylum','read 23 December 2026'],
stena:['Stena Line: passports on Dublin and Rosslare routes','https://www.stenaline.ie/customer-service/pre-travel/what-identification-documents-do-i-need-to-travel/passport-requirements-on-dublin-and-rosslare-routes','from 28 September 2026'],
im:['Isle of Man Government: travel information','https://www.gov.im/categories/travel-traffic-and-motoring/immigration/travel-information','read 23 December 2026'],
je:['Government of Jersey: visa and passport requirements','https://www.gov.je/Travel/InformationAdvice/Visitors/Pages/VisaPassportRequirements.aspx','read 23 December 2026'],
gg:['States of Guernsey: immigration','https://www.gov.gg/immigration','read 23 December 2026'],
petgb:['GOV.UK: bringing your pet to Great Britain','https://www.gov.uk/bring-pet-to-great-britain','read 23 December 2026'],
petni:['GOV.UK: taking your pet to Northern Ireland','https://www.gov.uk/taking-your-pet-abroad/travelling-to-northern-ireland','read 23 December 2026'],
petda:['DAERA: travelling with pets','https://www.daera-ni.gov.uk/articles/travelling-pets','modified 9 December 2026'],
petie:['Irish Government: pet travel between Great Britain and Ireland','https://assets.gov.ie/static/documents/09fe3ad4/1._changes-to-the-rules-for-pet-travel-cats-dogs-ferrets-between-ireland-and-GB_update_22.4.26.pdf','22 April 2026'],
peteu:['GOV.UK: taking your pet to an EU country','https://www.gov.uk/taking-your-pet-abroad/travelling-to-an-eu-country','read 23 December 2026'],
petim:['Isle of Man Government: travelling with pets','https://www.gov.im/categories/travel-traffic-and-motoring/travelling-with-pets/','read 23 December 2026'],
petimni:['Isle of Man Government: pets to Northern Ireland, questions and answers','https://www.gov.im/categories/travel-traffic-and-motoring/travelling-with-pets/travelling-with-pets-from-isle-of-man-to-northern-ireland-faqs/','checks from 4 June 2025'],
petje:['Government of Jersey: pets between Jersey, the UK and the islands','https://www.gov.je/Industry/PetsAndLivestock/PetMovements/Pages/TravelJerseyPetUKIoMCIs.aspx','read 23 December 2026'],
petgg:['States of Guernsey: pet movements','https://www.gov.gg/petmovements','modified 25 June 2026'],
hda:['DAERA: moving horses to Great Britain, Ireland and beyond','https://www.daera-ni.gov.uk/articles/information-equine-movements-gb-ireland-eu-member-states-and-third-countries','modified 25 November 2026'],
hgbni:['DAERA: importing horses from Great Britain','https://www.daera-ni.gov.uk/articles/importing-equines-great-britain','modified 25 June 2026'],
hieni:['DAERA: importing horses from the EU, including Ireland','https://www.daera-ni.gov.uk/articles/importing-equidae-european-union','modified 22 December 2026'],
hexp:['GOV.UK: export horses and ponies, special rules','https://www.gov.uk/guidance/export-horses-and-ponies-special-rules','updated 4 December 2026'],
himp:['GOV.UK: import live animals from the EU to Great Britain','https://www.gov.uk/guidance/import-live-animals-and-germinal-products-from-the-eu-to-great-britain','updated 22 September 2026'],
hie:['Irish Government: guidance note on moving horses','https://assets.gov.ie/117770/ecedc318-d69e-4eb7-bf99-ac07c1af3aff.pdf','January 2022'],
him:['Isle of Man Government: importing horses','https://www.gov.im/categories/business-and-industries/agriculture/horses/importation-of-horses-into-the-isle-of-man/','updated 12 May 2026'],
hje:['Government of Jersey: keeping and moving livestock','https://www.gov.je/Industry/PetsAndLivestock/Livestock/Pages/KeepingAndMovingLivestock.aspx','licence from 7 December 2026'],
hgg:['States of Guernsey: horses','https://www.gov.gg/horses','modified 19 June 2023'],
mlabel:['GOV.UK: used farm and forestry machinery to Northern Ireland','https://www.gov.uk/guidance/move-used-agricultural-and-forestry-machinery-to-northern-ireland-using-ni-plant-health-labels','updated 29 September 2025'],
mda:['DAERA: used farm machinery, plants and plant products','https://www.daera-ni.gov.uk/articles/used-agricultural-forestry-machinery-and-plants-and-plant-products','modified 9 December 2026'],
mport:['Defra Plant Health Portal: used machinery to Northern Ireland and the EU','https://planthealthportal.defra.gov.uk/trade/exports/exports-to-the-eu/special-export-requirements/exporting-used-agricultural-machinery-to-ni-and-eu','updated 11 August 2025'],
mie:['Irish Government: Trader Notice 5 of 2021, used machinery from Great Britain','https://assets.gov.ie/123143/5a59dab1-d3c0-4f82-b58a-a46d7c61bb6a.pdf','11 February 2021'],
msasa:['Scottish Government (SASA): importing plants and used farm machinery','https://www.sasa.gov.uk/importing-plants-plant-products-and-used-farm-machinery','updated 25 April 2025'],
faqie:['Irish Government: import controls, questions and answers','https://assets.gov.ie/120287/0367d517-8297-43a8-9b5d-28a59cbb6ea3.pdf','24 January 2021'],
sps:['GOV.UK: changes to moving plants and machinery to Northern Ireland','https://www.gov.uk/guidance/changes-to-moving-plants-and-uafm-from-great-britain-to-northern-ireland','updated 20 November 2026'],
nigb:['GOV.UK: travelling between Great Britain and Northern Ireland with goods','https://www.gov.uk/bringing-goods-into-uk-personal-use/travelling-between-great-britain-and-northern-ireland','read 23 December 2026'],
qnig:['GOV.UK: qualifying goods from Northern Ireland','https://www.gov.uk/guidance/moving-qualifying-goods-from-northern-ireland-to-the-rest-of-the-uk','updated 31 January 2025'],
fgb:['GOV.UK: bringing food into Great Britain','https://www.gov.uk/bringing-food-into-great-britain/meat-dairy-fish-animal-products','read 23 December 2026'],
ffmd:['Defra: ban on personal meat and dairy imports from the EU','https://www.gov.uk/government/news/government-extends-ban-on-personal-meat-imports-to-protect-farmers-from-foot-and-mouth','11 April 2025'],
fni:['GOV.UK: customs information for Northern Ireland','https://www.gov.uk/government/publications/travelling-to-the-uk/uk-customs-information-northern-ireland-accessible-version','updated 8 December 2026'],
fda:['DAERA: summary of personal food import restrictions','https://www.daera-ni.gov.uk/articles/summary-personal-food-import-restrictions','modified 9 December 2026'],
fie:['Irish Government: personal goods in luggage or by post','https://www.gov.ie/en/publication/4b74a-information-on-personal-consignments-in-luggage-or-through-postal-courier-online-services','read 23 December 2026'],
fim:['Isle of Man Government: importing food and animal products','https://www.gov.im/about-the-government/departments/environment-food-and-agriculture/regulation-directorate/animal-health/importation-of-food-and-animal-products/','read 23 December 2026'],
fje:['Government of Jersey: importing animal products','https://www.gov.je/Travel/InformationAdvice/ImportsExports/Pages/ImportingAnimalProductsJersey.aspx','read 23 December 2026'],
fgg:['States of Guernsey: food imports','https://www.gov.gg/foodimports','modified 2 May 2025'],
pfgb:['GOV.UK: fruit, vegetables, nuts and seeds into Great Britain','https://www.gov.uk/bringing-food-into-great-britain/fruit-vegetables-nuts-seeds','read 23 December 2026'],
pgb:['GOV.UK: bringing plants and wood into Great Britain','https://www.gov.uk/bringing-plants-and-wood-into-great-britain/from-eu-switzerland-liechtenstein','read 23 December 2026'],
pda:['DAERA: import and export plants','https://www.daera-ni.gov.uk/articles/import-and-export-plants','modified 9 December 2026'],
pseed:['Defra Plant Health Portal: seed from Great Britain to Northern Ireland','https://planthealthportal.defra.gov.uk/trade/exports/trade-with-northern-ireland/movements-to-northern-ireland-from-gb/moving-seed-from-gb-with-a-phytosanitary-certificate-to-ni/','updated 11 August 2025'],
pnigb:['Defra Plant Health Portal: plants from Northern Ireland to Great Britain','https://planthealthportal.defra.gov.uk/trade/exports/trade-with-northern-ireland/movements-to-gb-from-northern-ireland/','updated 11 August 2025'],
pim:['Isle of Man Government: plant health','https://www.gov.im/about-the-government/departments/environment-food-and-agriculture/agriculture-and-food-directorate/plant-health/','read 23 December 2026'],
pje:['Government of Jersey: importing and exporting plants','https://www.gov.je/Industry/FarmingFishing/PlantsProduce/Pages/ImportExport.aspx','read 23 December 2026']
};
var ISLSRC={IM:'im',JE:'je',GG:'gg'};
var DAERA_IMP='DAERA imports (daeratradeimports@daera-ni.gov.uk)',DAERA_PL='DAERA plant health (planthealth@daera-ni.gov.uk, 0300 200 7847)',
 APHA_PL='APHA plant health (0300 1000 313)',DAFM_PET='the Irish Department of Agriculture (01 607 2827, or +353 1 607 2827 from abroad)',DAFM_PL='the Irish Department of Agriculture (plantandpests@agriculture.gov.ie)',
 IM_AH='the Isle of Man Animal Health team (animalhealth@gov.im, 01624 685844)',JE_PL='Jersey’s Plant Security Team (plantpassports@gov.je, 01534 445808)',GG_SVO='the States Veterinary Officers in Guernsey (svo@gov.gg, 01481 221161)';

function A(status,title,points,src){return {status:status,title:title,points:points,src:src}}
function uk(p){return p==='GB'||p==='NI'}
/* Is the Irish immigration line crossed? If not, the passport question is not needed. */
function crosses(a){return (a.from==='IE')!==(a.to==='IE')}
function needsVisaQ(a){return crosses(a)&&(a.who==='visitor'||(a.who==='ie'&&a.to!=='IE')||(a.who==='uk'&&a.to==='IE'))}

/* ---------- people ---------- */
function carrier(a){
 if(a.mode==='land')return null;
 if(a.mode==='sea'&&((a.from==='GB'&&a.to==='IE')||(a.from==='IE'&&a.to==='GB')))return 'Your ferry company can ask for more than the law does. Stena Line accepts only a passport, or an Irish passport card, on Dublin–Holyhead and Rosslare–Fishguard.';
 return 'Your airline or ferry company sets its own ID rules, and some accept only a passport. Check before you leave home.';
}
function person(a){
 var r=person0(a),c=carrier(a);
 if(c){r.points.push(c);if(/Stena/.test(c))r.src.push('stena')}
 return r;
}
function person0(a){
 var to=a.to,from=a.from,T=PLACE[to],land=a.mode==='land';
 if(a.who==='bi'){
  if(to==='IE')return A('ok','British and Irish citizens can travel freely',[land?'You need no documents to cross the land border.':'The law does not require a passport, but Irish immigration officers can ask you to prove your nationality. Carry a passport, or an Irish passport card.','You can visit, live and work in Ireland without a visa or permit.'],['fcdo','taoi']);
  if(ISL[to])return A('ok','British and Irish citizens can travel freely',['Carry photo ID. You do not need a passport by law.','A right to visit is not a right to work or settle: the island runs its own rules on jobs and housing.'],[ISLSRC[to]]);
  if(from==='IE')return A('ok','British and Irish citizens can travel freely',[land?'You need no documents to cross the land border.':'You do not have to show a passport to Border Force, but you can be asked to prove who you are and your nationality.'],['ukcta']);
  if(ISL[from])return A('ok','British and Irish citizens can travel freely',['You do not need a passport. A Border Force officer can ask for proof of identity, such as a driving licence.'],['ukcta']);
  return A('ok','This is a journey within the UK',['There is no passport control between Great Britain and Northern Ireland.'],['nigb','ukcta']);
 }
 if(a.who==='ref')return refugee(a);
 if(!crosses(a)){
  if(uk(from)&&uk(to))return A('ok','This is a journey within the UK',['Your visa, ETA or other UK permission covers Great Britain and Northern Ireland alike. Carry proof of it.','If you go by way of Dublin or another Irish port, you enter a second immigration system. Check that as two journeys.'],['ukcta']);
  if(uk(to))return A('ok','Permission from the island also covers the UK',['You do not need an ETA if you have valid permission to be in the island or the UK. The same conditions apply, including any limit on work.','Carry proof of your permission. If you have none, you must apply before you travel.'],['ukcta','staff']);
  return A('ok','Permission to be in the UK or another island also covers '+T,['The same conditions apply, including how long you can stay. Carry photo ID and proof of your permission.','Work is different: the island runs its own work permit rules.'],['ukcta',ISLSRC[to]]);
 }
 if(to==='IE'){
  if(a.who==='ie')return A('ok','You are returning to the country where you live',['Carry your passport and your Irish Residence Permit, or your national identity card if you are an EU, EEA or Swiss citizen.','If your Irish permission has expired, or you do not have an Irish Residence Permit, check with Irish Immigration before you leave.'],['ciperm']);
  if(a.visa==='eu')return A('ok','EU, EEA and Swiss citizens need no visa',['Carry your passport or national identity card.','Coming back is different: the UK does not accept most national identity cards, so take your passport.'],['ciperm','ukcta']);
  var stay=land?'If you cross by land, you may not stay longer than one month without written permission from the Irish Minister for Justice.':'An immigration officer decides how long you can stay. The usual limit for a visit is three months.';
  var work='If you are coming to work or do business, you must report to a registration officer within seven days when you cross by land. You may also need an employment permit.';
  if(a.visa==='novisa')return A('ok','No Irish visa, but limits apply',['Carry your passport.',stay].concat(land?[work]:['You need permission to work. A visit does not give it.']),land?['civisa','act']:['civisa','ciperm']);
  if(a.visa==='visa')return A('do','You need an Irish visa before you go',['A UK visa does not normally let you into Ireland'+(a.who==='uk'?', even if you live in the UK. There is no check at the land border to tell you so, but the rule still applies.':'.'),
   'Exception 1: Chinese and Indian visitors whose short-stay UK visa is marked “BIVS”.','Exception 2: visitors from listed countries who entered the UK on a short-stay visa, under the Irish visa waiver. It does not cover people with more than 180 days’ leave to be in the UK. The published scheme runs only to 31 December 2026, and no extension had been found by 23 December 2026.',stay],['civisa','waiver','act']);
  return A('ask','Check whether your nationality needs an Irish visa',['Irish and UK visa lists are not the same, so do not rely on the UK answer.',stay],['civisa','act']);
 }
 /* from Ireland to the UK or an island */
 if(a.who==='uk')return A('ok','Your UK or island permission covers you',['You do not need an ETA or a new visa while your permission is valid.','Carry your passport, and make sure your eVisa is linked to it.'],['etaie','ukcta']);
 var six='You can normally stay up to six months on a first visit from Ireland, and up to two months on later visits if you have not left the Common Travel Area in between.';
 if(a.visa==='visa')return A('do','You need a visa before you go',['An Irish visa does not let you into the UK, unless it is one marked “BIVS” under the British-Irish Visa Scheme.',
   a.who==='ie'?'Living lawfully in Ireland does not remove the need for a visa.':'There is no immigration check at the land border, but the rule still applies there.',ISL[to]?'Visas for the islands are applied for in the same way as UK visas.':'One UK visa covers Great Britain, Northern Ireland and the islands.'],['ukcta','ukvisa'].concat(ISL[to]?[ISLSRC[to]]:[]));
 if(a.visa==='eu'||a.visa==='novisa'){
  var id=a.visa==='eu'?'Carry your passport. Most EU, EEA and Swiss national identity cards are not accepted, unless you have settled or pre-settled status or another listed exception.':'Carry your passport.';
  if(a.who==='ie'){
   if(to==='JE'||to==='GG')return A('ask','Ask the island whether you need an ETA',['The UK and the Isle of Man exempt people who live lawfully in Ireland and travel from there. '+T+'’s own page does not say whether it does the same.',id],[ISLSRC[to],'etaie']);
   return A('ok','No ETA, but carry proof that you live in Ireland',['People who live lawfully in Ireland do not need an ETA when they travel from Ireland or the islands.','If you are 16 or over, carry an original document such as an Irish Residence Permit, Irish driving licence, medical card or Permanent Residence Certificate.',id,'This does not work if you fly in from outside the Common Travel Area.'],['etaie',to==='IM'?'im':'staff']);
  }
  if(ISL[to])return A('do','Get an ETA before you go',['It costs £20. Each person needs one, including babies and children.','The islands and the UK recognise each other’s ETAs, so you need only one.',id],['eta','staff',ISLSRC[to]]);
  return A('do','Get an ETA before you go'+(land?', even for a day trip':''),['It costs £20. Each person needs one, including babies and children.','From 5 January 2027 the rule has more force. If you need an ETA and arrive from Ireland without one, you no longer get automatic permission to be in the UK.',
   land?'There is no immigration check at the land border, so nobody will remind you.':'Border Force can check your documents on arrival.',id,six],['eta','si','staff','ukcta']);
 }
 return A('ask','Check whether you need a visa or an ETA',['Nearly every visitor who is not British or Irish needs one or the other. An Irish visa does not count.',a.who==='ie'?'If your nationality needs only an ETA, living lawfully in Ireland exempts you. If it needs a visa, it does not.':'From 5 January 2027, people who need an ETA and arrive in the UK from Ireland without one no longer get automatic permission to be there.'],['ukvisa',a.who==='ie'?'etaie':'si']);
}
function refugee(a){
 var to=a.to,ni=(a.from==='NI'||a.to==='NI');
 var nd='nidirect says there is no common travel area for asylum seekers and refugees between Northern Ireland and the Republic, and that you need the Home Office’s permission to cross.';
 if(!crosses(a)){
  if(a.ref==='uk'&&uk(a.from)&&uk(to))return A('ok','This is a journey within the UK',['You do not need a visa. Carry your refugee travel document or eVisa.','Do not go by way of Dublin: that is a separate immigration system.'],['ukcta']);
  if(a.ref==='uk')return A('ask','Ask before you travel',['UK permission normally carries over to and from the islands, but the official pages checked do not deal with refugees by name.'],['ukcta',ISLSRC[to]||ISLSRC[a.from]]);
  return A('ask','Get advice before you travel',[a.ref==='claim'?'No official page was found that sets out this journey for people waiting for an asylum decision. Your conditions may limit where you can go or live.':'You need permission to be in the UK or the islands first. An Irish refugee travel document does not give it.','Speak to your solicitor or adviser before you book.'],a.ref==='claim'?['nid']:['carr','ukcta']);
 }
 if(a.ref==='claim')return A('no','Do not cross without permission',[ni?nd:'You have no general right to travel between the UK and Ireland while you wait for a decision.','Crossing could affect your claim. Speak to your solicitor or adviser first.'],['nid']);
 if(to==='IE'){
  if(a.ref==='ie')return A('ok','You are returning to the country that recognised you',['Carry your Irish refugee travel document and your Irish Residence Permit.'].concat(ni?[nd]:[]),['civisa'].concat(ni?['nid']:[]));
  return A('do','You need an Irish visa before you go',['Ireland asks for a visa from anyone whose refugee travel document was issued by another country, including the UK.'].concat(ni?[nd]:[]),['civisa'].concat(ni?['nid']:[]));
 }
 if(a.ref==='uk')return A('ok','No visa needed with a UK refugee travel document',['Carry the document with you.'].concat(ni?[nd+' If you left without it, get advice before you return.']:[]),['carr'].concat(ni?['nid']:[]).concat(ISL[to]?[ISLSRC[to]]:[]));
 return A('do','You need a UK visa before you go',['The UK asks for a visa from anyone whose refugee travel document was issued by another country, including Ireland.'].concat(ni?[nd]:[]),['carr'].concat(ni?['nid']:[]).concat(ISL[to]?[ISLSRC[to]]:[]));
}

/* ---------- pets ---------- */
var CHIP='Microchip, fitted before or at the same time as the rabies vaccination.',RAB='Rabies vaccination, at least 21 full days before travel for a first vaccination.',
 TAPE='Dogs only: tapeworm treatment from a vet, 24 to 120 hours before you arrive.',AHC='An animal health certificate from an official vet.',EUP='A valid EU pet passport. Vets in Northern Ireland can issue them to people whose main home is there.';
function pet(a){
 var f=a.from,t=a.to,o=a.owner||'GB';
 if(t==='GB'){
  if(f==='IE')return A('do','Microchip, rabies vaccination and a travel document',[CHIP,RAB,'One of: an EU pet passport, an animal health certificate issued in Great Britain in the last six months, or a Great Britain pet health certificate.','No tapeworm treatment if you come direct from Ireland, and no approved route is needed.','Banned dog breeds, including the XL Bully, need a valid certificate of exemption.'],['petgb']);
  return A('ok','No pet passport or health certificate',[f==='NI'?'There are no checks from Northern Ireland to Great Britain. Pets that live in Northern Ireland must be microchipped before they leave.':'Pets from the islands need no travel document.','Banned dog breeds, including the XL Bully, need a valid certificate of exemption.'],f==='NI'?['petgb','petni','petda']:['petgb']);
 }
 if(t==='NI'){
  if(f==='GB'){
   if(o==='GB')return A('do','A free pet travel document and a microchip',['Apply online for a Northern Ireland pet travel document. It is free and lasts for as long as you own the pet. No vet visit, rabies vaccination or tapeworm treatment is needed.','By ferry, scan the microchip at the port. By air, tell DAERA at least 10 working days before you travel.','It does not cover a trip on into the Republic, even for a day. That needs an animal health certificate and a rabies vaccination.'],['petni','petda']);
   if(o==='NI')return A('ok','Coming home: a microchip is enough',['Pets that live in Northern Ireland do not need the travel document. They must be microchipped.','By air, tell DAERA at least 10 working days before you travel.'],['petni','petda']);
   return A('do','The free Northern Ireland scheme does not cover you',['It is for pets that live in the UK. Yours must meet the fuller rules:',CHIP,RAB,AHC,TAPE,'Enter through Belfast or Larne, or a listed airport.'].concat(o==='IE'?['DAERA’s page does not say whether an EU pet passport will do for a pet that lives in the Republic. Ask '+DAERA_IMP+'.']:[]),['petda'].concat(o==='IS'?['petimni']:[]));
  }
  if(f==='IE')return A('do','Microchip, rabies vaccination and a passport or certificate',[CHIP,RAB,o==='GB'||o==='IS'?'The animal health certificate your pet entered Ireland on. It lasts six months for onward travel.':EUP,'No tapeworm treatment between Ireland and Northern Ireland.'],['petda'].concat(o==='GB'||o==='IS'?['peteu']:[]));
  return A('do','Full health papers, and a check on arrival',[CHIP,RAB,AHC,TAPE,'Enter through Belfast or Larne, or a listed airport. Every pet’s papers and microchip are checked.','This applies even to pets that live in Northern Ireland and are coming home, and to pets from Great Britain that go by way of the island.'],['petimni','petda']);
 }
 if(t==='IE'){
  if(f==='NI')return A('do','Microchip, rabies vaccination and a passport or certificate',[CHIP,RAB,o==='GB'||o==='IS'?'An animal health certificate from an official vet. The free Northern Ireland pet travel document does not count, and pet passports are no longer valid for people who live in Great Britain.':EUP,'No tapeworm treatment between Northern Ireland and Ireland.'],['petda','petie']);
  if(f==='GB')return A('do','Full health papers, and set ports of entry',[CHIP,RAB,o==='GB'||o==='IS'?'An animal health certificate from an official vet, new for each trip and used within 10 days. Pet passports are no longer valid for people who live in Great Britain.':'An EU pet passport issued in an EU country or Northern Ireland, or an animal health certificate.',TAPE,'Tell the port or airport before you arrive. Enter through Dublin, Rosslare or Cork (Ringaskiddy) ports, or Dublin, Cork or Shannon airports.'],['petie','peteu']);
  return A('ask','Plan for full health papers, and ask first',['The Irish guidance covers Great Britain, not the islands. Plan for a microchip, rabies vaccination, animal health certificate and, for dogs, tapeworm treatment.','Confirm with '+DAFM_PET+'.'],['petie']);
 }
 if(f==='IE'){
  if(t==='IM')return A('do','Similar rules to Ireland to Great Britain',[CHIP,RAB,'A pet passport or health certificate.','Tell the Isle of Man’s Department of Environment, Food and Agriculture before you travel direct.','Pit Bull Terrier, Dogo Argentino, Fila Brasileiro, Japanese Tosa and XL Bully dogs are banned. A UK exemption certificate is not valid there.'],['petim','petgb']);
  if(t==='GG')return A('ask','Allowed by private boat or plane; ask about ferries and flights',['Guernsey’s page says pets can come from Ireland with their owners by private boat or plane without prior approval. Commercial carriers must be approved.','Confirm the health papers with '+GG_SVO+'.'],['petgg']);
  return A('ask','Ask Jersey before you book',['Jersey’s page covers the UK, the Isle of Man and the other Channel Islands. It does not mention Ireland.'],['petje']);
 }
 var isl=t==='IM'?['No health papers are needed from '+PLACE[f]+(ISL[f]?'. The Isle of Man’s page mentions this for private boats, so ask your carrier.':'.'),'Pit Bull Terrier, Dogo Argentino, Fila Brasileiro, Japanese Tosa and XL Bully dogs are banned. A UK exemption certificate is not valid there.']:
  t==='JE'?['No pet passport, vaccination or health papers are needed.','XL Bully type dogs need a licence. Dogs and cats must be at least eight weeks old to fly.']:['No pet passport, vaccination or health papers are needed. The minimum age is eight weeks.','Your carrier may ask for a fitness-to-travel certificate.'];
 if(uk(f)||ISL[f]){
  if(f==='NI')isl.push('Coming back is harder: a pet returning to Northern Ireland from the islands needs a rabies vaccination, an animal health certificate and a check on arrival.');
 }
 return A('ok','No health papers for the way there',isl,[t==='IM'?'petim':t==='JE'?'petje':'petgg'].concat(f==='NI'?['petimni']:[]));
}

/* ---------- horses ---------- */
function horse(a){
 var f=a.from,t=a.to,SL='Horses going for slaughter have extra rules.';
 if((f==='NI'&&t==='IE')||(f==='IE'&&t==='NI'))return A('ok','A valid horse passport is enough',['No health certificate is needed between Northern Ireland and the Republic. The passport must travel with the horse.',SL],f==='NI'?['hda','hie']:['hieni','hie']);
 if(f==='NI'&&t==='GB')return A('ok','A valid horse passport, if you go direct',['No health certificate is needed on a direct sailing. Report to the DAERA inspection facility at Belfast or Larne before check-in; no booking is needed.','By way of Dublin or Rosslare, you need an export health certificate and must tell the Irish authorities in advance.','Coming back is harder: see the rules from Great Britain to Northern Ireland before you leave.'],['hda']);
 if(f==='GB'&&t==='NI')return A('do','Health certificate, blood test and 24 hours’ notice',['An export health certificate from an official vet. Most horses need certificate 8431.','A negative blood test for equine infectious anaemia, taken within 30 or 90 days of travel depending on the horse. Residency and separation periods also apply.','Notice to DAERA on the TRACES NT system at least 24 hours before arrival. Enter through Larne or Belfast and report to the inspector.','Registered horses coming home within 30 days of a race, competition or cultural event can use certificate 8433, with no blood test. For FEI events the limit is 90 days, on certificate 8434.','Start weeks ahead with your vet.'],['hgbni','hexp']);
 if(f==='GB'&&t==='IE')return A('do','Health certificate, 24 hours’ notice and set ports',['A UK export health certificate, a horse passport and, for most horses, a blood test. Residency and separation periods also apply.','Customs papers, and notice on TRACES NT at least 24 hours before arrival.','Enter through Dublin or Rosslare ports, or Dublin or Shannon airports.'],['hexp','hie']);
 if(f==='IE'&&t==='GB')return A('do','Irish health certificate and advance notice',['An export health certificate from the Irish Department of Agriculture, and a valid horse passport.','The importer in Great Britain must give notice on the IPAFFS system before arrival. Customs rules apply.'],['himp','hie']);
 if(t==='IM'){
  if(f==='GB')return A('do','A self-certified import licence',['Apply before you travel. The licence lasts 30 days and a copy must travel with the horse.','Clean and disinfect the lorry or trailer, and spray it against midges.','Sail from Liverpool or Heysham.','Horses not fully vaccinated against equine flu must be isolated for 14 days.'],['him']);
  return A('ask','Ask the Animal Health team first',['The Isle of Man’s published licence is for horses from Great Britain. Different licensing may apply from '+PLACE[f]+'.','Contact '+IM_AH+'.'],['him']);
 }
 if(t==='JE'){
  if(f==='GB'||f==='GG')return A('ok','A valid horse passport',['Jersey’s page asks for an equine passport and does not mention an import licence for this journey.'].concat(f==='GB'?['If the horse is staying, you may need to declare it to customs and pay GST.']:[]),['hje']);
  if(f==='NI'||f==='IE')return A('do','Health certificate, licence and isolation',['An export health certificate, a passport with Section IX completed, and Jersey’s General Licence.','A government vet inspects the horse after 48 hours’ isolation.'].concat(f==='IE'?['Jersey’s page says “EU”, which includes Ireland, but does not name it. Confirm before you book.']:[]),['hje']);
  return A('ask','Ask Jersey’s vets first',['Jersey’s page does not cover horses from the Isle of Man.'],['hje']);
 }
 if(t==='GG'){
  if(f==='IE')return A('ask','Ask the States Veterinary Officers first',['Guernsey’s general licence covers the UK, Jersey and the Isle of Man, not Ireland. Contact '+GG_SVO+'.'],['hgg']);
  return A('do','Passport, microchip and a notification form',['Send Guernsey’s animal import notification before you travel. The general licence then covers the horse, unless there are disease restrictions where it comes from.','Spray the vehicle against midges before loading.'].concat(f==='NI'?['The page says “UK” and does not name Northern Ireland, so confirm with '+GG_SVO+'.']:[]),['hgg']);
 }
 var who=t==='NI'?DAERA_IMP:t==='IE'?'the Irish Department of Agriculture':'APHA (03000 200 301)';
 return A('ask','Ask before you book',['No official page was found that covers horses from '+PLACE[f]+' to '+PLACE[t]+'.'].concat(t==='GB'?[]:['Plan for a health certificate and 24 hours’ notice, as for horses from Great Britain.']).concat(['Contact '+who+'.']),t==='NI'?['hgbni']:t==='IE'?['hie']:['himp']);
}

/* ---------- used farm machinery ---------- */
function machine(a){
 var f=a.from,t=a.to,CL='Clean it inside and out: no soil, plants or debris. Check wheel arches, tyres and the undercarriage.',
  Q='Whether a quad bike counts depends on its customs code, and the guidance does not name quads.';
 if(f==='GB'&&t==='NI')return A('do','Cleaned, with a plant health label or certificate',[CL,'Businesses can use a Northern Ireland plant health label. Both the sender and the receiver must be registered for the scheme.','Otherwise it needs a phytosanitary (plant health) certificate from the authority in Great Britain.','Machinery that came in on the label must stay in Northern Ireland. It cannot go on to the Republic.','The guidance is written for traders. It does not say what a private owner bringing home one machine should do. '+Q+' Ask '+DAERA_PL+'.','The label scheme closes on 1 March 2028, under the planned UK-EU agreement.'],['mlabel','mda','sps']);
 if(f==='GB'&&t==='IE')return A('do','Cleaned, with a plant health certificate and 24 hours’ notice',[CL,'A phytosanitary (plant health) certificate from the authority in Great Britain.','The importer must be registered with the Irish Department of Agriculture and give 24 hours’ notice. Customs rules apply.','The same applies if you drive it off the boat at Larne or Belfast and on to the Republic.',Q],['mie','mport']);
 if((f==='NI'&&t==='IE')||(f==='IE'&&t==='NI'))return A('ok','No new checks between Northern Ireland and the Republic',['The Irish Government says no new checks or controls apply to goods moving in either direction.'].concat(f==='NI'?['The exception: a machine brought from Great Britain on a Northern Ireland plant health label cannot go on to the Republic. It needs a phytosanitary certificate.']:[]).concat(['Clean it anyway. Soil carries disease from farm to farm.']),['faqie'].concat(f==='NI'?['mlabel']:[]));
 if(f==='NI'&&t==='GB')return A('ok','No declaration or certificate found for this journey',['Goods that are freely in Northern Ireland can move to Great Britain as they did before 2021. Travellers do not have to declare goods.','No page was found that deals with used machinery on this journey by name.','Think about the way back: returning it to Northern Ireland needs cleaning and a label or certificate.','Clean it anyway. Soil carries disease from farm to farm.'],['qnig','nigb','mlabel']);
 if(f==='IE'&&t==='GB')return A('do','Cleaned, with an Irish plant health certificate',['A phytosanitary certificate from the Irish authorities, confirming that it has been cleaned and is free of soil and plant debris. New machinery is exempt.','Give notice on the IPAFFS system before arrival. Customs rules apply.',Q],['msasa']);
 var who=t==='NI'?DAERA_PL:t==='IE'?DAFM_PL:t==='GB'?APHA_PL:t==='JE'?JE_PL:t==='IM'?'the Isle of Man’s Department of Environment, Food and Agriculture':'the States of Guernsey';
 return A('ask','Ask before you move it',['No official page was found that covers used farm machinery from '+PLACE[f]+' to '+PLACE[t]+'.',CL,'Ask '+who+' whether you need a plant health certificate.'],t==='NI'?['mda']:t==='IE'?['mie']:t==='GB'?['msasa']:t==='JE'?['pje']:t==='IM'?['pim']:['fgg']);
}

/* ---------- meat, dairy and other food from animals ---------- */
function food(a){
 var f=a.from,t=a.to;
 if(t==='GB'){
  if(f==='IE')return A('no','No meat or dairy from Ireland',['You cannot bring in beef, pork, lamb, mutton, goat or venison, products made from them, or any milk, butter, cheese or yoghurt. This includes sandwiches and duty-free.','You can bring poultry, fish, eggs and honey for yourself, and up to 2kg of powdered infant milk or medical food.','The ban covers all EU countries. The official page makes no exception for Ireland. Fines in England can reach £5,000.'],['fgb','ffmd']);
  return A('ok','No ban on food for your own use',['The ban on meat and dairy from the EU does not apply to travellers arriving from '+PLACE[f]+'.'],f==='NI'?['ffmd','nigb']:['ffmd']);
 }
 if(t==='NI'){
  if(f==='IE')return A('ok','Allowed, for your own use',['You can bring meat, dairy and other animal products from an EU country, if they are free from disease. Keep them in their original packaging.'],['fni','fda']);
  if(f==='GB')return A('ask','The official pages are not clear',['Northern Ireland bans personal meat and dairy from most countries outside the EU. DAERA’s pages do not say whether that covers a traveller’s food from Great Britain.','Ask '+DAERA_IMP+' if it matters to you.'],['fda','fni']);
  return A('ask','Probably not allowed: ask first',['Meat, honey and dairy are banned from most places outside the EU. The pages do not name '+PLACE[f]+' in the food rules.','Ask '+DAERA_IMP+'.'],['fni','fda']);
 }
 if(t==='IE'){
  if(f==='NI')return A('ok','Allowed, as before Brexit',['The Irish Government says personal goods can move from Northern Ireland with no new checks.'],['fie']);
  var allow='You can bring bread, cakes, biscuits, chocolate, sweets, pasta without meat, and packaged soup stocks and flavourings.';
  if(f==='GB')return A('no','No meat or dairy from Great Britain',['You cannot bring in meat, milk or anything made from them, including sandwiches with a meat or cheese filling.',allow],['fie']);
  return A('no','Treat meat and dairy as banned',['The Irish rules ban meat and milk products from outside the EU. They do not name '+PLACE[f]+', which is not in the EU.',allow],['fie']);
 }
 var EU='You cannot bring in beef, pork, lamb or goat, or dairy such as milk, butter and cheese. Fish, poultry, eggs and honey are allowed for your own use.';
 if(t==='JE'||t==='GG'){
  var s=t==='JE'?'fje':'fgg';
  if(f==='IE')return A('no','No meat or dairy from Ireland',[EU,'These are temporary measures against animal disease and cover all EU countries.'],[s]);
  return A('ok','Allowed, except liquid cow’s milk',['No liquid cow’s milk can be brought in from anywhere.'],[s]);
 }
 if(f==='IE')return A('ask','The official page may be out of date: ask first',['It allows personal amounts of meat, dairy and fish from the EU. It also says it follows UK rules closely, and Great Britain has since banned meat and dairy from the EU.','Ask '+IM_AH+'.'],['fim','ffmd']);
 return A('ok','No restriction found',['The Isle of Man’s page sets limits on food from abroad. It lists none for '+PLACE[f]+'.'],['fim']);
}

/* ---------- fruit and vegetables ---------- */
var FIVE='Bananas, coconuts, dates, durians and pineapples need no certificate.';
function fruit(a){
 var f=a.from,t=a.to;
 if(t==='GB'){
  if(f==='IE')return A('ok','Allowed, for your own use',['Fruit, vegetables and nuts from the EU are allowed.','Potatoes are the exception: they need a plant health certificate.'],['pfgb','pgb']);
  if(f==='NI')return A('ok','Allowed',['Travellers do not have to declare goods from Northern Ireland to Great Britain.'],['nigb']);
  return A('ask','No rule found for the islands',['GOV.UK does not say how its personal rules treat fruit and vegetables from '+PLACE[f]+'. Ask '+APHA_PL+'.'],['pfgb']);
 }
 if(t==='NI'){
  if(f==='IE')return A('ok','Allowed, for your own use',['It must be grown in the EU and free from pests and disease. Keep the receipt or label.'],['fni','fda']);
  return A('no','Not without a plant health certificate',['There is no personal allowance for plant products from '+(f==='GB'?'Great Britain':'outside the EU')+', and the certificates are issued to businesses, not private travellers.',FIVE].concat(f==='GB'?['The rules are due to change on 1 March 2028.']:['DAERA’s page does not name '+PLACE[f]+', so ask if it matters to you.']),f==='GB'?['pda','sps']:['pda']);
 }
 if(t==='IE'){
  if(f==='NI')return A('ok','Allowed, as before Brexit',['The Irish Government says personal goods can move from Northern Ireland with no new checks.'],['fie']);
  return A('no','Not without a plant health certificate',['Fruit, vegetables and other plant products from outside the EU need one, shown where you enter.',FIVE].concat(f==='GB'?[]:['The page does not name '+PLACE[f]+', which is not in the EU.']),['fie']);
 }
 if(t==='GG')return f==='IE'?A('ok','Allowed, except potatoes',['Potatoes need a plant health certificate, even for your own use.'],['fgg']):A('ok','No restriction',['Guernsey sets no limits on fruit, vegetables or nuts from the UK, Jersey or the Isle of Man.'],['fgg']);
 return A('ask','No clear personal rule found',[t==='JE'?'Jersey’s plant page is written mainly for businesses. Ask '+JE_PL+'.':'The Isle of Man’s plant health page does not cover fruit and vegetables from '+PLACE[f]+' for your own use. Ask the Department of Environment, Food and Agriculture.'],[t==='JE'?'pje':'pim']);
}

/* ---------- plants, seeds and bulbs ---------- */
function plant(a){
 var f=a.from,t=a.to;
 if(t==='GB'){
  if(f==='IE')return A('do','Plants, potatoes and many seeds need a certificate',['Plants for planting need a phytosanitary (plant health) certificate from the Irish authorities. So do seeds of tomato, pepper, onion, leek, peas and most garden beans.','Over 2kg of plants for planting must also be inspected on arrival.'],['pgb']);
  if(f==='NI')return A('ok','Plants already in Northern Ireland can move freely',['Travellers do not have to declare goods. Plants sold by a nursery keep their EU plant passport.'],['pnigb','nigb']);
  return A('ask','No rule found for the islands',['GOV.UK does not say how its personal rules treat plants from '+PLACE[f]+'. Ask '+APHA_PL+'.'],['pgb']);
 }
 if(t==='NI'){
  if(f==='IE')return A('ok','Allowed, with exceptions',['Plants must be grown in the EU, free from pests and disease, and for your own use. Keep the receipt or label.','No ash plants or ash seeds for planting. Some other trees must be notified to DAERA.'],['fni','pda']);
  return A('no','Private travellers cannot bring them',['There is no personal allowance'+(f==='GB'?' from Great Britain':' from outside the EU')+', even for a packet of seeds or a houseplant. Certificates are issued only for plants from registered growers.',f==='GB'?'Buy from a seller that sends plants to Northern Ireland under the plant health label, or buy locally.':'DAERA’s page does not name '+PLACE[f]+'. Ask '+DAERA_PL+'.'].concat(f==='GB'?['This is due to ease on 1 March 2028, under the planned UK-EU agreement.']:[]),f==='GB'?['pda','pseed','sps']:['pda']);
 }
 if(t==='IE'){
  if(f==='NI')return A('ok','Allowed, as before Brexit',['The Irish Government says personal goods can move from Northern Ireland with no new checks.'],['fie']);
  return A('no','Not without a plant health certificate',['Plants, seeds and bulbs from outside the EU need a phytosanitary certificate, shown where you enter.'].concat(f==='GB'?[]:['The page does not name '+PLACE[f]+', which is not in the EU.']),['fie']);
 }
 if(t==='JE')return A(f==='IE'?'ask':'do',f==='IE'?'Ask Jersey first':'Plants need a plant passport',[f==='IE'?'EU plants fall under import rules written mainly for businesses.':'Jersey asks for a plant passport on plants from the UK, and discourages private imports.','Ask '+JE_PL+'.'],['pje']);
 if(t==='GG')return f==='IE'?A('ask','Seeds are allowed; ask about plants',['Seeds for your own use are allowed from the EU. Potatoes need a plant health certificate. The page does not cover living plants.'],['fgg']):A('ask','Seeds are allowed; ask about plants',['Guernsey sets no limits on seeds from the UK, Jersey or the Isle of Man. The page does not cover living plants.'],['fgg']);
 return A('ask','Ask the island first',[f==='IE'?'Some plants, seeds and soil from the EU need a plant health certificate, and importers must register.':'The plant health page does not set out rules for '+PLACE[f]+'.','Ask the Isle of Man’s Department of Environment, Food and Agriculture.'],['pim']);
}

var ITEMS=[['pet','Dog, cat or ferret',pet],['horse','Horse or pony',horse],['machine','Used tractor, quad bike or farm machinery',machine],['food','Meat, dairy or other food from animals',food],['fruit','Fruit or vegetables',fruit],['plant','Plants, seeds or bulbs',plant]];
function check(a){
 var out=[],p=person(a);p.key='you';p.label='You';out.push(p);
 ITEMS.forEach(function(i){if((a.items||[]).indexOf(i[0])>-1){var r=i[2](a);r.key=i[0];r.label=i[1];out.push(r)}});
 return out;
}
var api={PLACE:PLACE,S:S,ITEMS:ITEMS,check:check,crosses:crosses,needsVisaQ:needsVisaQ};
if(typeof module!=='undefined'&&module.exports){module.exports=api;return}

/* ---------- page ---------- */
var $=function(i){return document.getElementById(i)},f=$('f');
var WORD={ok:'Fine to go',do:'Arrange first',no:'Not allowed',ask:'Ask first'};
function e(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
function val(n){var x=f.querySelector('input[name="'+n+'"]:checked');return x?x.value:''}
function landOnly(){var x=$('from').value+$('to').value;return x==='NIIE'||x==='IENI'}
function read(){return {from:$('from').value,to:$('to').value,mode:landOnly()?'land':val('mode'),who:val('who'),visa:val('visa'),ref:val('ref'),owner:val('owner'),items:[].map.call(f.querySelectorAll('input[name="item"]:checked'),function(x){return x.value})}}
var opts='<option value="">Choose a place</option>'+Object.keys(PLACE).map(function(k){return '<option value="'+k+'">'+e(cap(PLACE[k]))+'</option>'}).join('');
$('from').innerHTML=opts;$('to').innerHTML=opts;
$('items').innerHTML=ITEMS.map(function(i){return '<label><input type="checkbox" name="item" value="'+i[0]+'"><span>'+e(i[1])+'</span></label>'}).join('');
function sync(){
 var a=read(),both=a.from&&a.to&&a.from!==a.to;
 $('modes').hidden=!both||landOnly();$('landnote').hidden=!both||!landOnly();
 $('visaq').hidden=!both||!needsVisaQ(a);$('refq').hidden=a.who!=='ref';
 $('vleg').textContent=a.to==='IE'?'Does your nationality need a visa to visit Ireland?':'Does your nationality need a visa to visit the UK?';
 $('vlink').href=a.to==='IE'?S.civisa[1]:S.ukvisa[1];
 $('ownerq').hidden=a.items.indexOf('pet')<0;
}
function show(){
 var a=read(),m=[];
 if(!a.from)m.push('where you start');if(!a.to)m.push('where you are going');
 if(a.from&&a.from===a.to){$('err').textContent='Choose two different places.';$('to').focus();return}
 if(a.from&&a.to&&!a.mode)m.push('how you will travel');if(!a.who)m.push('who is travelling');
 if(a.from&&a.to&&needsVisaQ(a)&&!a.visa)m.push('whether you need a visa');if(a.who==='ref'&&!a.ref)m.push('which description fits you');
 if(a.items.indexOf('pet')>-1&&!a.owner)m.push('where the pet lives');
 if(m.length){$('err').textContent='Please tell us '+m.join(', ').replace(/, ([^,]*)$/,' and $1')+'.';return}
 $('err').textContent='';
 var h='<h2 id="rt">'+e(cap(PLACE[a.from]))+' to '+e(PLACE[a.to])+'</h2>';
 check(a).forEach(function(r){
  h+='<section class="card '+r.status+'"><p class="tag"><b>'+WORD[r.status]+'</b> '+e(r.label)+'</p><h3>'+e(r.title)+'</h3><ul>'+r.points.map(function(x){return '<li>'+e(x)+'</li>'}).join('')+'</ul><p class="src">Official source'+(r.src.length>1?'s':'')+': '+r.src.map(function(k){return '<a href="'+e(S[k][1])+'" rel="noopener">'+e(S[k][0])+'</a> ('+e(S[k][2])+')'}).join('; ')+'</p></section>';
 });
 if((a.from==='GB'&&a.to==='NI')||(a.from==='NI'&&a.to==='GB'))h+='<p class="box">These answers are for a direct journey. If you go by way of Dublin or Rosslare, check it as two journeys.</p>';
 h+='<div class="btns noprint"><button type="button" id="back">Check the journey back</button><button type="button" class="alt" id="pr">Print this result</button></div>';
 var res=$('res');res.innerHTML=h;res.focus({preventScroll:true});res.scrollIntoView({block:'start'});
 $('pr').onclick=function(){print()};
 $('back').onclick=function(){
  var x=$('from').value;$('from').value=$('to').value;$('to').value=x;
  [].forEach.call(f.querySelectorAll('input[name="visa"]'),function(i){if(i.value!=='eu')i.checked=false});
  sync();var b=read();
  if(needsVisaQ(b)&&!b.visa){res.innerHTML='';$('err').textContent='The visa rules differ on the way back. Please answer the visa question again.';$('visaq').scrollIntoView({block:'center'});f.querySelector('input[name="visa"]').focus({preventScroll:true});return}
  show();
 };
}
f.addEventListener('change',function(ev){
 if((ev.target.id==='to'||ev.target.id==='from'))[].forEach.call(f.querySelectorAll('input[name="visa"]'),function(i){if(i.value!=='eu')i.checked=false});
 $('res').innerHTML='';sync();
});
f.addEventListener('reset',function(){setTimeout(function(){$('res').innerHTML='';$('err').textContent='';sync()},0)});
f.addEventListener('submit',function(ev){ev.preventDefault();show()});
sync();
})(this);
