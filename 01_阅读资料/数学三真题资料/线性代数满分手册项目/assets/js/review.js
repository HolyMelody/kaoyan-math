(() => {
const $=id=>document.getElementById(id);
const questions=[
['非齐次方程组 Ax=b 有解的充要条件是什么？',['r(A)=r(A,b)','det A≠0','r(A)=未知数个数'],0,'相容只看两个秩是否相等。det 只适用于方阵；秩等于未知数个数对应唯一性，不是有解的必要条件。','space.html#space-s5'],
['n 阶矩阵 A 可逆，下列哪项不一定成立？',['r(A)=n','Ax=0 只有零解','任意两行都相同'],2,'可逆要求满秩和零空间平凡，因此不可能有两行相同；其余两项均为等价表述。','matrix.html#matrix-s4'],
['初等矩阵左乘 A 与右乘 A 分别对应什么？',['行变换与列变换','列变换与行变换','都只对应行变换'],0,'左乘组合 A 的行，右乘组合 A 的列。必须再核对是哪一种初等操作。','matrix.html#matrix-s5'],
['相似矩阵一定相同的量是？',['每个元素','特征多项式、迹与行列式','特征向量的具体坐标'],1,'相似表示同一操作换基；特征多项式、迹和行列式是不变量，具体坐标一般会变化。','structure.html#structure-s5'],
['矩阵有 n 个不同特征值，能否对角化？',['能，因为对应特征向量线性无关','不能','还需所有特征值非零'],0,'不同特征值的特征向量线性无关，因此有 n 个无关特征向量。零特征值不妨碍对角化。','structure.html#structure-s6'],
['二次型 x₁²+2bx₁x₂+x₂² 正定的条件是？',['b<1','|b|<1','b>0'],1,'矩阵为 [[1,b],[b,1]]，顺序主子式为 1 与 1-b²，需 |b|<1。','quadratic.html#quadratic-s6'],
['正交矩阵 Q 的核心性质是？',['Q²=I','QᵀQ=I','det Q=1'],1,'QᵀQ=I 保证保持内积。det Q 也可以是 -1，例如反射。','quadratic.html#quadratic-s3'],
['伴随矩阵的核心恒等式是？',['AA*=Aᵀ','AA*=det(A)I','AA*=I'],1,'AA*=A*A=det(A)I 即使 A 不可逆也成立；A 可逆时才进一步得到 A⁻¹=A*/detA。','structure.html#structure-s3']];
$('quiz').innerHTML=questions.map((q,i)=>`<fieldset class="exam-card" data-q="${i}"><legend><b>${i+1}. ${q[0]}</b></legend>${q[1].map((o,j)=>`<label style="display:block;margin:6px"><input type="radio" name="q${i}" value="${j}"> ${o}</label>`).join('')}<div class="lab-feedback" id="feedback${i}"></div></fieldset>`).join('');
$('gradeQuiz').onclick=()=>{let score=0,done=0;questions.forEach((q,i)=>{const chosen=document.querySelector(`input[name=q${i}]:checked`),f=$('feedback'+i);if(chosen){done++;if(+chosen.value===q[2]){score++;f.textContent='✓ '+q[3];f.style.color='#087f77';}else{f.textContent='再核对：'+q[3];f.style.color='#a64b29';}}else f.textContent='尚未作答。';});$('quizScore').textContent=`${score} / ${questions.length}　已作答 ${done} 题。答错后先回到条件，不要只记选项。`;localStorage.setItem('la-quiz-score',score);};
$('resetQuiz').onclick=()=>{document.querySelectorAll('#quiz input').forEach(x=>x.checked=false);document.querySelectorAll('.lab-feedback').forEach(x=>x.textContent='');$('quizScore').textContent='已清空，可重新作答。';};
const checks=[['space','我能由秩判定方程组的解，并写出基础解系。','space.html'],['matrix','我能解释乘法顺序、初等矩阵和逆矩阵。','matrix.html'],['structure','我能求特征方向，并说明相似与对角化的关系。','structure.html'],['quadratic','我能写出二次型矩阵，并用两种方法判定正定。','quadratic.html']];let state=JSON.parse(localStorage.getItem('la-checks')||'{}');
function progress(){const n=checks.filter(([id])=>state[id]).length;$('reviewProgress').style.width=n/checks.length*100+'%';$('progressText').textContent=`四主题独立完成度：${n} / ${checks.length}。${n===4?'已完成一轮，请用真题继续检验。':'未勾选的主题回到正文与实验室补齐。'}`;localStorage.setItem('la-checks',JSON.stringify(state));}
$('checklist').innerHTML=checks.map(([id,text,href])=>`<label class="exam-card" style="display:block"><input type="checkbox" data-check="${id}" ${state[id]?'checked':''}> ${text} <a href="${href}">回到主题 →</a></label>`).join('');document.querySelectorAll('[data-check]').forEach(x=>x.onchange=()=>{state[x.dataset.check]=x.checked;progress()});progress();
function filter(){const t=$('filterTheme').value,y=$('filterYear').value,q=$('filterText').value.trim().toLowerCase();let n=0;document.querySelectorAll('.exam-card[data-theme]').forEach(c=>{const ok=(!t||c.dataset.theme===t)&&(!y||c.dataset.year===y)&&(!q||c.dataset.search.toLowerCase().includes(q));c.hidden=!ok;if(ok)n++;});$('examCount').textContent=`显示 ${n} 题`;}
['filterTheme','filterYear','filterText'].forEach(id=>$(id).oninput=filter);filter();
})();
