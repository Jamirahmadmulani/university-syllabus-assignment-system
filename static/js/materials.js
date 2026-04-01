function loadTopics(){

let subject_id = document.getElementById("subject").value;

fetch("/get_materials",{

method:"POST",

headers:{
"Content-Type":"application/x-www-form-urlencoded"
},

body:"subject_id="+subject_id

})

.then(res=>res.json())

.then(data=>{

let html="";

data.forEach(function(m){

html+=`
<div class="topic">
📄 ${m.title}
<br>
<a href="/${m.file}" download>Download</a>
</div>
`;

})

document.getElementById("topics").innerHTML=html;

})

}