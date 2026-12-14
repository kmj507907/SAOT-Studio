const depthPreviewFit=document.createElement('div');depthPreviewFit.id='depthSamplePreview';depthPreviewFit.className='hidden';$('sampleBtn').after(depthPreviewFit);
function updateDepthPreviewFit(){let show=mode===2&&!!depthField;depthPreviewFit.classList.toggle('hidden',!show);if(!show){depthPreviewFit.replaceChildren();return}let image=document.createElement('img');image.src=depthField.canvas.toDataURL('image/png');image.alt=tr('已加载的深度图','Loaded depth map');let text=document.createElement('span');text.textContent=tr('深度图已加载','Depth map loaded');let b=document.createElement('button');b.textContent=tr('下载','Download');b.onclick=()=>{let a=document.createElement('a');a.href=image.src;a.download='depth-map.png';a.click()};depthPreviewFit.replaceChildren(image,text,b)}
const controlsFit=controls;controls=function(){controlsFit();updateDepthPreviewFit()};
const labelsFit=labels;labels=function(){labelsFit();updateDepthPreviewFit()};
const cinemaSampleControls=controls;controls=function(){cinemaSampleControls();$('sampleBtn').classList.toggle('hidden',!([1,2].includes(mode)||(mode===3&&cfg().cinemaKind!=='3d')));};
const cinemaSampleGuide=guide5;guide5=function(){cinemaSampleGuide();let sec=document.createElement('section');sec.innerHTML=tr('<h3>二维动画示例</h3><p>进入影视动画，选择2D，点击加载兔子示例。选择动画效果后点击运行，再点击播放。示例仅加载素材，不自动生成。</p>','<h3>2D animation example</h3><p>In Cinema, choose 2D and Load bunny sample. Choose an effect, click Run, then Play. Loading the example does not generate an animation.</p>');$('guide').append(sec)};

const viewFit=applyView;applyView=function(){viewFit();$('stage').classList.toggle('zoomed-fit',parseFloat($('views').style.width)>100)};
new MutationObserver(()=>{$('stage').classList.toggle('zoomed-fit',parseFloat($('views').style.width)>100)}).observe($('views'),{attributes:true,attributeFilter:['style']});

mode=0;change(0);
applyThemeFinal();

