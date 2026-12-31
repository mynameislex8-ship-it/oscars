"one drawn icon per award category, 24 by 24, line only; class f = filled"
import json
I={
'Picture':'<path d="M3 5h18v14H3z"/><path d="M7 5v14M17 5v14M3 9.700h4M3 14.300h4M17 9.700h4M17 14.300h4"/><path class="f" d="M12 8.600l1.050 2.200 2.400.3-1.750 1.650.45 2.400L12 14l-2.150 1.150.45-2.400-1.750-1.650 2.400-.3z"/>',
'Director':'<path d="M5 3.500v7M19 3.500v7M5 4.500h14v4H5zM4 12.500h16M6 12.500l12 8M18 12.500l-12 8M4.500 20.500h3M16.500 20.500h3"/>',
'Actor':'<path d="M8 3L4 5.500V21h16V5.500L16 3l-4 7z"/><path class="f" d="M12 6.200L9 4.500v3.600l3-1.500 3 1.500V4.500z"/><path d="M12 10v11"/><path class="f" d="M12.900 14a.9.9 0 1 1-1.800 0 .9.900 0 0 1 1.800 0zM12.900 17.500a.9.9 0 1 1-1.800 0 .9.900 0 0 1 1.800 0z"/>',
'Actress':'<path d="M9 2.500v3.200C9 8 8.500 9 9.500 11.500h5C15.500 9 15 8 15 5.700V2.500M9 5.700c1.600 1.300 4.400 1.300 6 0M9.500 11.500C8.500 15.500 6 19 4.500 21.500h15C18 19 15.500 15.500 14.500 11.500M12 14v7.500"/>',
'Supporting Actor':'<path d="M7 16V5.500C7 4.300 17 4.300 17 5.500V16"/><path d="M2.500 16.500c3 3 16 3 19 0-1-1.300-3-1-4.500-.5-3 1-7 1-10 0-1.500-.5-3.500-.8-4.500.5z"/><path d="M7 12c3 1.200 7 1.200 10 0"/>',
'Supporting Actress':'<path d="M4 3.500C4 10 7.500 13.500 12 13.500S20 10 20 3.500"/><path d="M12 13.500l3 3.500-3 4.500L9 17zM9 17h6"/><path class="f" d="M7.600 11.200a1 1 0 1 1-2 0 1 1 0 0 1 2 0zM18.400 11.200a1 1 0 1 1-2 0 1 1 0 0 1 2 0z"/>',
'Original Screenplay':'<path d="M12 21.500l-5-9 2.500-7h5l2.500 7zM12 21.500v-8"/><circle cx="12" cy="12" r="1.500"/><path d="M9.500 5.500v-3h5v3"/>',
'Adapted Screenplay':'<path d="M12 6.500C9.500 4.500 6 4 2.500 4.500v14c3.500-.5 7 0 9.500 2 2.500-2 6-2.500 9.500-2v-14C18 4 14.500 4.500 12 6.500zM12 6.500v14M5.500 8.500c1.300 0 2.500.2 3.700.7M5.500 12c1.300 0 2.500.2 3.700.7M18.500 8.500c-1.300 0-2.500.2-3.700.7M18.500 12c-1.300 0-2.500.2-3.700.7"/>',
'Animated Feature':'<path d="M4 21L14.500 10.500M12.500 8.500l4 4L18 11l-4-4z"/><path class="f" d="M7 2.500l.9 2.600 2.600.9-2.600.9L7 9.500l-.9-2.600L3.500 6l2.600-.9zM19 14l.7 2.300 2.300.7-2.300.7L19 20l-.7-2.300L16 17l2.300-.7z"/><path d="M19.500 3v4M17.500 5h4"/>',
'International Feature':'<circle cx="12" cy="12" r="9.500"/><path d="M2.500 12h19M12 2.500c3.300 2.600 4.500 6 4.500 9.500s-1.200 6.900-4.500 9.500c-3.300-2.600-4.500-6-4.500-9.500S8.700 5.100 12 2.500z"/>',
'Documentary Feature':'<path d="M2.500 11h12.500v9H2.500zM15 14.200l6.500-3v8.600l-6.500-3"/><circle cx="5.700" cy="6.700" r="3"/><circle cx="12.300" cy="7.200" r="2.500"/>',
'Casting':'<path d="M3 8V3h5M16 3h5v5M21 16v5h-5M8 21H3v-5"/><circle cx="12" cy="9.800" r="2.800"/><path d="M6.800 18c.4-3 2.500-4.500 5.200-4.500s4.800 1.500 5.200 4.500"/>',
'Cinematography':'<circle cx="12" cy="12" r="9.500"/><path d="M12 7.500l9 1.500M15.900 9.750l3.200 8.500M15.900 14.250l-5.700 7M12 16.500L3 15M8.100 14.250L4.900 5.750M8.100 9.750l5.700-7M12 7.500l3.900 2.250v4.500L12 16.500l-3.900-2.250v-4.500z"/>',
'Film Editing':'<circle cx="6" cy="18" r="3"/><circle cx="18" cy="18" r="3"/><path d="M7.700 15.500L17 2.500M16.300 15.500L7 2.500"/>',
'Production Design':'<path d="M2.500 21h19M4 21V9.500h16V21M2.500 9.500L12 3l9.500 6.500zM9.500 21v-5a2.500 2.500 0 0 1 5 0v5M6.800 13v4M17.200 13v4"/>',
'Costume Design':'<path d="M12 9.500V8c2.200-.4 2.500-1.500 2.500-2.400A2.500 2.500 0 0 0 9.500 5.500M12 9.500L2.800 16c-1 .8-.6 2.500.8 2.500h16.800c1.400 0 1.800-1.700.8-2.500z"/>',
'Makeup & Hairstyling':'<path d="M4 21.500v-7h6v7zM5 14.500V11h4v3.500M5 11V6l4-3v8"/><path d="M17.500 12v9.500M14.500 12h6L20 9h-5zM15 9c-.8-2.500 1-4 2.500-6.500C19 5 20.800 6.500 20 9"/>',
'Original Score':'<path d="M2.500 6h19M2.500 10h19M2.500 14h19M2.500 18h19"/><ellipse class="f" cx="8" cy="16" rx="2.600" ry="2"/><ellipse class="f" cx="16.500" cy="14" rx="2.600" ry="2"/><path d="M10.500 16V5l8.500-2v11"/>',
'Original Song':'<path d="M14 3.500a4.500 4.500 0 1 1 6.500 6.500l-3 1.500-5-5z"/><path d="M12.500 7L3 18.500 5.500 21 17 11.500M5.500 21c2 1.500 5 .5 6-1"/>',
'Sound':'<path d="M3 10v4M6.600 7v10M10.200 3.500v17M13.800 8v8M17.400 5v14M21 10v4"/>',
'Visual Effects':'<path d="M12 2v4.500M12 17.500V22M2 12h4.500M17.500 12H22M4.900 4.900l2.700 2.700M16.400 16.400l2.700 2.700M19.100 4.900l-2.700 2.700M7.600 16.400l-2.700 2.700"/><path class="f" d="M12 8.500l1 2.500 2.500 1-2.500 1-1 2.500-1-2.500-2.500-1 2.500-1z"/>',
'Stunt Design':'<circle cx="15.500" cy="4.500" r="2"/><path d="M14 8.500L9.500 13l4 2.500-1.500 6M9.500 13L5 14.500 2.500 19M14 8.500L9.500 7 6.500 9.500M14 8.500l2.500 3.500 4-.5"/>',
'Comedy':'<path d="M4 4.500c5 2 11 2 16 0v7c0 5-3.500 8.500-8 9.500-4.500-1-8-4.500-8-9.500zM7.500 10q1.500-1.500 3 0M13.500 10q1.500-1.500 3 0M8 14q4 4.500 8 0"/>',
'Animated Short':'<path d="M2.500 20.500h19M3 15c1-6 4-6 5.500 4M8.500 19c1.200-10 5-12 7-6"/><circle cx="17.500" cy="7" r="3.500"/><path d="M16 6.200a2 2 0 0 1 1.500-1"/>',
'Documentary Short':'<rect x="9" y="2.500" width="6" height="11" rx="3"/><path d="M5.500 10.500a6.500 6.500 0 0 0 13 0M12 17v4.500M8 21.500h8M9 6.500h2.500M9 9.500h2.500"/>',
'Live Action Short':'<path d="M3 10.500h18V20.500H3zM3 10.500L2.300 6.700 20 3.500l.7 3.700zM6.800 5.900l2.700 3.300M11.800 5l2.700 3.300M16.700 4.100l2.700 3.300"/>',
}
JS="const CI="+json.dumps(I)+""";const seal=(i,n=44,disc=0)=>`<span class="ci" aria-hidden="true" style="width:${n}px;height:${n}px${disc?';background:#253b5c':''}"><svg width="${disc?n*.6:n*.8}" height="${disc?n*.6:n*.8}" viewBox="0 0 24 24">${CI[D[i].c]||CI[D[i].c.replace('Best ','')]}</svg></span>`;
"""
CSS=".ci{flex:none;border-radius:50%;display:flex;align-items:center;justify-content:center}.ci svg{fill:none;stroke:#bda15b;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round;overflow:visible}.ci .f{fill:#bda15b;stroke:none}\n.sheet.bl{background:#253b5c;color:#fff8ea}.sheet.bl .row{border-color:rgba(255,248,234,.2)}.sheet.bl .x{background:#19283e;color:#fff8ea}.sheet.bl :focus-visible{outline-color:#bda15b}\n"
