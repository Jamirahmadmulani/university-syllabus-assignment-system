// University → Colleges

$("#university").change(function(){

let id = $(this).val()

$.post("/get_colleges",{id:id},function(data){

let html = '<option>Select College</option>'

data.forEach(function(c){

html += `<option value="${c.id}">${c.name}</option>`

})

$("#college").html(html)

})

})


// College → Courses

$("#college").change(function(){

let id = $(this).val()

$.post("/get_courses",{id:id},function(data){

let html = '<option>Select Course</option>'

data.forEach(function(c){

html += `<option value="${c.id}">${c.name}</option>`

})

$("#course").html(html)

})

})



// Course → Years

$("#course").change(function(){

let id = $(this).val()

$.post("/get_years",{id:id},function(data){

let html = '<option>Select Year</option>'

data.forEach(function(y){

html += `<option value="${y.id}">${y.name}</option>`

})

$("#year").html(html)

})

})



// Year → Semesters

$("#year").change(function(){

let id = $(this).val()

$.post("/get_semesters",{id:id},function(data){

let html = '<option>Select Semester</option>'

data.forEach(function(s){

html += `<option value="${s.id}">${s.name}</option>`

})

$("#semester").html(html)

})

})



// Semester → Subjects

$("#semester").change(function(){

let id = $(this).val()

$.post("/get_subjects",{id:id},function(data){

let html = '<option>Select Subject</option>'

data.forEach(function(s){

html += `<option value="${s.id}">${s.name}</option>`

})

$("#subject").html(html)

})

})