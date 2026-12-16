// Shared by the app (CSV import) and scripts/add_features.js (built-in data).
// Turns a product's review tags into profile-fit scores (-1..1) and attribute strengths (0..1).
(function(root){
  const FIT={ // [positive mentions in pros/best uses/description, complaints in cons]
    oily:[/good for oily|great for oily|perfect for oily|oily skin|oil[- ]?control|controls? oil|oil[- ]free|mattif|shine control|keeps me matte/g,/greasy|gets oily|made me oily|oily by|too shiny|slides? off|separat|breaks? down|melt/g],
    dry:[/good for dry|great for dry|perfect for dry|dry skin|hydrat|moistur|not drying|non[- ]drying|nourish/g,/drying|dries (out|my)|dry patches|clings? to dry|flak|emphasi[sz]es dry|accentuates dry|made my skin dry|looks dry/g],
    sens:[/sensitive|non[- ]irritat|gentle|hypoallergenic|fragrance[- ]free|no irritation/g,/irritat|burn|itch|rash|reaction|sting|allerg/g],
    acne:[/no break ?outs?|doesn.?t break|didn.?t break|non[- ]?comedogenic|noncomedogenic|acne[- ]prone|doesn.?t clog/g,/breaks? (me )?out|broke me out|breakouts|clog|caus\w* acne|pimple/g],
    mature:[/mature|doesn.?t settle|blurs? (fine|lines|wrinkles)|anti[- ]aging|smooths? (fine )?lines/g,/settles|fine lines|wrinkle|creas|ages? (me|appearance)/g],
    fair:[/fair|pale|lightest/g,/too dark|not light enough|darker than|oxidi[sz]/g],
    deep:[/deep|dark skin|brown skin|shade range|inclusive/g,/too light|ashy|not enough dark|no dark|grey|gray|white cast|flashback/g],
    cool:[/pink undertone|cool undertone|cool tone/g,/too yellow|too orange|too warm/g],
    warm:[/yellow undertone|warm undertone|golden/g,/too pink|too cool|ashy/g],
    olive:[/olive/g,/too pink|too orange/g],
  };
  const ATTR={matte:/matte|mattif|shine[- ]free/g,dewy:/dewy|glow|radian|luminous|satin finish/g,full:/full[- ]coverage|high coverage/g,
    light:/light coverage|sheer|buildable|lightweight/g,long:/long[- ]?lasting|long[- ]?wear|all[- ]day|24\s?h|stays (on|put)|transfer[- ]?proof|waterproof/g,
    hyd:/hydrat|moistur|nourish|hyaluronic|squalane|ceramide/g};
  const SCENT=/fragrance|scent|smell|perfum/g;
  const n=(t,re)=>(t.match(re)||[]).length;
  function extract(pros,cons,best,desc,name){
    const P=((pros||'')+' '+(best||'')).toLowerCase(),C=(cons||'').toLowerCase(),D=((desc||'')+' '+(name||'')).toLowerCase();
    const f={};
    for(const [k,[pos,neg]] of Object.entries(FIT)){const p=n(P,pos)+(n(D,pos)?1:0),c=n(C,neg);if(p||c)f[k]=+((p-c)/(p+c+2)).toFixed(2)}
    const a=Object.values(ATTR).map(re=>+(1-Math.exp(-(n(P,re)+2*Math.min(1,n(D,re)))/3)).toFixed(2));
    a.push(+(1-Math.exp(-n(C,SCENT)/2)).toFixed(2)); // scent complaints
    return {f,a};
  }
  root.Features={extract,ATTRS:['matte','dewy','full','light','long','hyd','scent']};
  if(typeof module!=='undefined')module.exports=root.Features;
})(typeof window!=='undefined'?window:globalThis);
