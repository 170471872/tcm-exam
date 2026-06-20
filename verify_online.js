const fs = require("fs");
const content = fs.readFileSync("C:/Users/liwen/.qclaw/workspace/tcm_exam/exam.html","utf-8");

// Check font sizes
const fonts = content.match(/font-size:\d+px/g);
const unique = [...new Set(fonts)].sort((a,b)=>parseInt(a.split(":")[1])-parseInt(b.split(":")[1]));
console.log("Font sizes:", unique.join(", "));

// Check nextJudge
const nj = content.indexOf("function nextJudge");
console.log("\nnextJudge:");
console.log(content.substring(nj, nj+420));

// Check optClick
const oc = content.indexOf("function optClick");
console.log("\noptClick start:");
console.log(content.substring(oc, oc+200));

// Check hint display
const hi = content.indexOf("const hint=$");
console.log("\nHint display:");
console.log(content.substring(hi, hi+150));

// Check gotoQ
const gq = content.indexOf("function gotoQ");
console.log("\ngotoQ:");
console.log(content.substring(gq, gq+180));
