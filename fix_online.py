import os, re, sys

BASE = r"C:\Users\liwen\.qclaw\workspace\tcm_exam"
TPL = os.path.join(BASE, "exam_template.html")

with open(TPL, "r", encoding="utf-8") as f:
    content = f.read()

# ========== 1. Font size +3px ==========
def bump_font_size(match):
    val = int(match.group(1))
    new_val = min(val + 3, 60)
    return f"font-size:{new_val}px"

content = re.sub(r'font-size:(\d+)px', bump_font_size, content)
print("Bumped font sizes by 3px")

# ========== 2. Change optClick to reset judgment on answer change ==========
old_optclick = '''function optClick(el,label){
  if(done&&mode!=="study")return;
  if(mode==="study")return;
  const q=qs[ix];'''

new_optclick = '''function optClick(el,label){
  if(done&&mode!=="study")return;
  if(mode==="study")return;
  const q=qs[ix];
  if(st[ix]!==undefined) delete st[ix];'''

if old_optclick in content:
    content = content.replace(old_optclick, new_optclick)
    print("Updated optClick")
else:
    print("WARNING: optClick pattern not found")

# ========== 3. Change hint display to only show when judged ==========
old_hint = '''  const hint=$("hint-area");
  hint.className="";hint.style.display="none";
  if(mode!=="study"&&(done||userAns!==undefined)){'''

new_hint = '''  const hint=$("hint-area");
  hint.className="";hint.style.display="none";
  if(mode!=="study"&&(done||st[ix]!==undefined)){'''

if old_hint in content:
    content = content.replace(old_hint, new_hint)
    print("Updated hint display")
else:
    print("WARNING: hint pattern not found")

# ========== 4. Change nextJudge to judge on first click ==========
old_nextjudge = '''function nextJudge(){
  if(ans[ix]!==undefined&&!done)st[ix]=(ans[ix]===qs[ix].answer)?"ok":"err";
  if(ix<qs.length-1){ix++;renderQ();}
}'''

new_nextjudge = '''function nextJudge(){
  if(ans[ix]===undefined)return;
  const q=qs[ix];
  if(st[ix]===undefined){
    // First click of Next: judge the answer
    let isCorrect=false;
    if(q.type==="multi"){
      isCorrect=(ans[ix]||"").split("").sort().join("")===q.answer.split("").sort().join("");
    }else{
      isCorrect=(ans[ix]===q.answer);
    }
    st[ix]=isCorrect?"ok":"err";
    renderQ();
    if(isCorrect){
      // Correct: auto-advance after a short delay
      setTimeout(function(){
        if(ix<qs.length-1){ix++;renderQ();}
      },600);
    }
  }else{
    // Already judged and wrong: advance on second click
    if(ix<qs.length-1){ix++;renderQ();}
  }
}'''

if old_nextjudge in content:
    content = content.replace(old_nextjudge, new_nextjudge)
    print("Updated nextJudge")
else:
    print("WARNING: nextJudge pattern not found")

# ========== 5. gotoQ should not judge on navigation ==========
old_gotoq = '''function gotoQ(i){
  if(mode!=="study"&&!done&&ans[ix]!==undefined){
    st[ix]=(ans[ix]===qs[ix].answer)?"ok":"err";
  }
  ix=i;renderQ();toggleDrawer(false);
}'''

new_gotoq = '''function gotoQ(i){
  // Navigation only; keep existing judgment if already judged
  ix=i;renderQ();toggleDrawer(false);
}'''

if old_gotoq in content:
    content = content.replace(old_gotoq, new_gotoq)
    print("Updated gotoQ")
else:
    print("WARNING: gotoQ pattern not found")

with open(TPL, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Template saved: {os.path.getsize(TPL)} bytes")

# ========== 6. Rebuild HTML ==========
sys.path.insert(0, BASE)
import build_html
import importlib
importlib.reload(build_html)

# ========== 7. Copy to desktop ==========
desktop = r"C:\Users\liwen\Desktop\中医康复模拟考试\exam.html"
with open(os.path.join(BASE, "exam.html"), "rb") as src, open(desktop, "wb") as dst:
    dst.write(src.read())
print("Copied to desktop")
