

%%writefile app.py

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="LEGEND ARCHERY 3D",
    page_icon="🏹",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
.stApp {
    background: #080e18;
    color: white;
}
header, footer {
    visibility: hidden;
}
.block-container {
    padding-top: 1rem;
    max-width: 1500px;
}
</style>
""", unsafe_allow_html=True)

st.title("🏹 LEGEND ARCHERY 3D")
st.caption("ULTIMATE 3D ARCHERY EXPERIENCE")

html = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
* {box-sizing:border-box}
body {
 margin:0;
 background:#080e18;
 color:white;
 font-family:Arial;
 overflow:hidden;
}
#game {
 width:100%;
 height:680px;
 position:relative;
 overflow:hidden;
 border-radius:15px;
 background:#101c29;
}
canvas {display:block}
#hud {
 position:absolute;
 top:15px;
 left:15px;
 right:15px;
 display:flex;
 justify-content:space-between;
 pointer-events:none;
 gap:8px;
}
.panel {
 background:rgba(5,12,25,.78);
 border:1px solid #426078;
 padding:12px 18px;
 border-radius:12px;
 font-size:14px;
}
.value {
 color:#ffca50;
 font-size:23px;
 font-weight:bold;
 margin-top:5px;
}
#message {
 position:absolute;
 top:100px;
 width:100%;
 text-align:center;
 font-size:25px;
 font-weight:bold;
 color:#ffda6b;
 text-shadow:0 2px 10px black;
 pointer-events:none;
}
#crosshair {
 position:absolute;
 left:50%;
 top:50%;
 transform:translate(-50%,-50%);
 color:#fff;
 font-size:26px;
 pointer-events:none;
 text-shadow:0 0 8px black;
}
#controls {
 position:absolute;
 bottom:15px;
 left:0;
 right:0;
 text-align:center;
 pointer-events:none;
}
#shoot {
 pointer-events:auto;
 background:linear-gradient(135deg,#ffb52e,#e66b19);
 border:0;
 border-radius:30px;
 padding:15px 42px;
 color:#111;
 font-weight:bold;
 font-size:17px;
 cursor:pointer;
 box-shadow:0 4px 20px #0008;
}
#help {
 margin-top:9px;
 font-size:12px;
 color:#fff;
 text-shadow:0 2px 5px black;
}
#loading {
 position:absolute;
 inset:0;
 display:flex;
 justify-content:center;
 align-items:center;
 background:#101c29;
 z-index:5;
}
</style>
</head>

<body>
<div id="game">

<div id="loading">LOADING 3D WORLD...</div>

<div id="hud">
 <div class="panel">
  SCORE
  <div class="value" id="score">0</div>
 </div>
 <div class="panel">
  ARROWS
  <div class="value" id="arrows">15</div>
 </div>
 <div class="panel">
  LEVEL
  <div class="value" id="level">1</div>
 </div>
</div>

<div id="message">AIM AT THE TARGET!</div>
<div id="crosshair">+</div>

<div id="controls">
 <button id="shoot">🏹 SHOOT ARROW</button>
 <div id="help">
  MOVE MOUSE TO AIM • CLICK OR PRESS SPACE TO SHOOT
 </div>
</div>

</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

<script>
(() => {

const container = document.getElementById("game");

if (!window.THREE) {
 document.getElementById("loading").innerText =
 "3D ENGINE COULD NOT LOAD. CHECK INTERNET CONNECTION.";
 return;
}

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x91c9e9);
scene.fog = new THREE.Fog(0x91c9e9,35,100);

const camera = new THREE.PerspectiveCamera(
 65,
 container.clientWidth/container.clientHeight,
 0.1,150
);

camera.position.set(0,2.2,7);
camera.lookAt(0,2,-25);

const renderer = new THREE.WebGLRenderer({
 antialias:true,
 powerPreference:"high-performance"
});

renderer.setSize(container.clientWidth,container.clientHeight);
renderer.setPixelRatio(Math.min(window.devicePixelRatio,1.5));
renderer.shadowMap.enabled=true;
renderer.shadowMap.type=THREE.PCFSoftShadowMap;

container.appendChild(renderer.domElement);

// Lighting
scene.add(new THREE.HemisphereLight(0xffffff,0x506040,1.7));

const sun = new THREE.DirectionalLight(0xffffff,2);
sun.position.set(-10,20,10);
sun.castShadow=true;
scene.add(sun);

// Ground
const ground = new THREE.Mesh(
 new THREE.PlaneGeometry(200,200),
 new THREE.MeshStandardMaterial({color:0x315d35})
);

ground.rotation.x=-Math.PI/2;
ground.position.y=-0.1;
ground.position.z=-30;
ground.receiveShadow=true;
scene.add(ground);

// Trees
function createTree(x,z) {
 const trunk = new THREE.Mesh(
  new THREE.CylinderGeometry(.18,.3,3,8),
  new THREE.MeshStandardMaterial({color:0x604027})
 );
 trunk.position.set(x,1.5,z);
 scene.add(trunk);

 const leaves = new THREE.Mesh(
  new THREE.ConeGeometry(1.8,5,8),
  new THREE.MeshStandardMaterial({color:0x164b2b})
 );
 leaves.position.set(x,4.3,z);
 scene.add(leaves);
}

for(let i=0;i<35;i++){
 createTree(
  (Math.random()>.5?1:-1)*(12+Math.random()*30),
  -Math.random()*90
 );
}

// Shooting target
const target = new THREE.Group();
scene.add(target);
target.position.set(0,4,-25);

const colors = [
 0xd91f26,
 0xffffff,
 0x1976d2,
 0xffdc30,
 0xffffff
];

const radii = [2,1.6,1.2,.8,.4];

for(let i=0;i<5;i++){
 const ring = new THREE.Mesh(
  new THREE.CircleGeometry(radii[i],64),
  new THREE.MeshStandardMaterial({
   color:colors[i],
   side:THREE.DoubleSide,
   roughness:.65
  })
 );
 ring.position.z=i*.015;
 target.add(ring);
}

// Center
const center = new THREE.Mesh(
 new THREE.CircleGeometry(.16,32),
 new THREE.MeshBasicMaterial({color:0xff321e})
);
center.position.z=.1;
target.add(center);

// Target stand
const stand = new THREE.Mesh(
 new THREE.CylinderGeometry(.12,.2,4,12),
 new THREE.MeshStandardMaterial({color:0x79512e})
);
stand.position.set(0, -3, -25);
scene.add(stand);

// Bow model
const bow = new THREE.Group();

const curve = new THREE.QuadraticBezierCurve3(
 new THREE.Vector3(0,1.1,0),
 new THREE.Vector3(.65,0,0),
 new THREE.Vector3(0,-1.1,0)
);

const bowMesh = new THREE.Mesh(
 new THREE.TubeGeometry(curve,40,.07,12,false),
 new THREE.MeshStandardMaterial({
  color:0x9b5724,
  metalness:.3,
  roughness:.4
 })
);

bow.add(bowMesh);

const stringGeo = new THREE.BufferGeometry().setFromPoints([
 new THREE.Vector3(0,1.1,.01),
 new THREE.Vector3(0,-1.1,.01)
]);

bow.add(new THREE.Line(
 stringGeo,
 new THREE.LineBasicMaterial({color:0xffffff})
));

bow.position.set(-.9,1.35,5.3);
scene.add(bow);

// Game state
let score=0;
let arrows=15;
let level=1;
let shots=[];
let mouse=new THREE.Vector2(0,0);
let targetX=0;
let time=0;
let messageTimer=0;
let gameOver=false;

const scoreEl=document.getElementById("score");
const arrowsEl=document.getElementById("arrows");
const levelEl=document.getElementById("level");
const messageEl=document.getElementById("message");

// Arrow creation
function makeArrow() {
 const arrow=new THREE.Group();

 const shaft=new THREE.Mesh(
  new THREE.CylinderGeometry(.025,.025,1.5,8),
  new THREE.MeshStandardMaterial({color:0xd7ad69})
 );

 shaft.rotation.x=Math.PI/2;
 arrow.add(shaft);

 const tip=new THREE.Mesh(
  new THREE.ConeGeometry(.09,.25,8),
  new THREE.MeshStandardMaterial({
   color:0xbfc6cc,
   metalness:.8
  })
 );

 tip.rotation.x=-Math.PI/2;
 tip.position.z=-.85;
 arrow.add(tip);

 return arrow;
}

// Aim
function updateMouse(event) {
 const rect=renderer.domElement.getBoundingClientRect();

 mouse.x=((event.clientX-rect.left)/rect.width)*2-1;
 mouse.y=-((event.clientY-rect.top)/rect.height)*2+1;
}

renderer.domElement.addEventListener("pointermove",updateMouse);

// Shooting
function shoot() {
 if(arrows<=0 || gameOver) return;

 const raycaster=new THREE.Raycaster();
 raycaster.setFromCamera(mouse,camera);

 const direction=raycaster.ray.direction.clone().normalize();

 const arrow=makeArrow();

 arrow.position.copy(camera.position).add(
  direction.clone().multiplyScalar(1.2)
 );

 arrow.quaternion.setFromUnitVectors(
  new THREE.Vector3(0,0,-1),
  direction
 );

 scene.add(arrow);

 shots.push({
  mesh:arrow,
  velocity:direction.multiplyScalar(32),
  age:0
 });

 arrows--;
 arrowsEl.innerText=arrows;
 messageEl.innerText="GOOD SHOT!";

 if(arrows===0){
  setTimeout(()=>{
   messageEl.innerText="ROUND FINISHED! RELOAD TO PLAY AGAIN.";
   gameOver=true;
  },1500);
 }
}

document.getElementById("shoot").addEventListener("click",shoot);

window.addEventListener("keydown",e=>{
 if(e.code==="Space"){
  e.preventDefault();
  shoot();
 }
});

// Animation loop
const clock=new THREE.Clock();

function animate() {
 requestAnimationFrame(animate);

 const dt=Math.min(clock.getDelta(),.04);
 time+=dt;

 // Smooth moving target
 targetX=Math.sin(time*.75)*7;
 target.position.x=targetX;
 target.position.y=4+Math.sin(time*1.2)*.8;

 // Arrow physics
 for(let i=shots.length-1;i>=0;i--){
  const s=shots[i];
  const old=s.mesh.position.clone();

  s.age+=dt;
  s.velocity.y-=9.81*dt;

  s.mesh.position.addScaledVector(s.velocity,dt);

  if(s.velocity.lengthSq()>0){
   s.mesh.quaternion.setFromUnitVectors(
    new THREE.Vector3(0,0,-1),
    s.velocity.clone().normalize()
   );
  }

  // Check collision near target
  if(old.z>-25 && s.mesh.position.z<=-25){
   const predicted=s.mesh.position.clone();
   const dx=predicted.x-target.position.x;
   const dy=predicted.y-target.position.y;
   const distance=Math.sqrt(dx*dx+dy*dy);

   if(distance<=2){
    let points=25;

    if(distance<=.4) points=100;
    else if(distance<=.8) points=75;
    else if(distance<=1.2) points=50;

    score+=points;
    scoreEl.innerText=score;
    messageEl.innerText="🎯 TARGET HIT! +"+points;

    if(score>=level*300){
     level++;
     levelEl.innerText=level;
     messageEl.innerText="⭐ LEVEL "+level+" UNLOCKED!";
    }
   } else {
    messageEl.innerText="MISSED! TRY AGAIN";
   }

   scene.remove(s.mesh);
   shots.splice(i,1);
   continue;
  }

  if(s.age>5){
   scene.remove(s.mesh);
   shots.splice(i,1);
  }
 }

 renderer.render(scene,camera);
}

animate();

document.getElementById("loading").style.display="none";

// Resize
window.addEventListener("resize",()=>{
 camera.aspect=container.clientWidth/container.clientHeight;
 camera.updateProjectionMatrix();
 renderer.setSize(container.clientWidth,container.clientHeight);
});

})();
</script>
</body>
</html>
"""

components.html(html, height=700, scrolling=False)
