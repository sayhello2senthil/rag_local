async function ask(){

    const question = document.getElementById("question").value
    
    const collection = document.getElementById("chat_collection").value

    const answerBox = document.getElementById("answer")

  
    const askButton = document.querySelector("button")

    // show loading
    answerBox.innerText = "Thinking..."
    askButton.disabled = true

    console.log("Console Successs")
    const res = await fetch("/chat", {
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
       body: JSON.stringify({
            question: question,
            collection: collection
        })
    })
    console.log(question)
    console.log(collection)
    const data = await res.json()

    let output = data.answer + "\n\nSources:\n"

    data.sources.forEach(s=>{
        output += "- " + s + "\n"
        console.log(output)
    })

    answerBox.innerText = output

    //answerBox.innerText = data.answer

    // enable button again
    askButton.disabled = false
}

async function upload(){

    const fileInput = document.getElementById("file")
    const file = fileInput.files[0]

    let collectionInput = document.getElementById("collection")

    let collection1 = collectionInput.value.trim()
    
    if(!collection1){
        collection1 = "default"
    }

    console.log("Collection being sent:", collection1)

    const formData = new FormData()

    formData.append("file", file)
    formData.append("collection", collection1)
console.log("Console Successs")
    await fetch("/upload",{
        method:"POST",
        body:formData
    })

    location.reload()
}

    // location.reload()
async function loadCollections(){

    const response = await fetch("/collections")

    const data = await response.json()
    console.log(data)

    const dropdown = document.getElementById("chat_collection")

    dropdown.innerHTML = ""

    data.collections.forEach(c => {

        const option = document.createElement("option")

        option.value = c
        option.text = c

        dropdown.appendChild(option)
    })
}
window.onload = function(){
    loadCollections()
    console.log("Test")
}