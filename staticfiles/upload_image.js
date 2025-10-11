const imageForm = document.getElementById('id_image');

imageForm.addEventListener('change', function(e) {
    console.log('imageForm')
    loadFile(e)
})

var loadFile = function(event) {
    previewImage(event.target.files[0])
};

function previewImage(file) {
    var output = document.getElementById('output');
    var upload = document.getElementById('upload_icon')
    output.src = URL.createObjectURL(file);
    if(!upload.classList.contains('hidden')) {
            upload.classList.add('hidden')
        }
    output.onload = function() {
        URL.revokeObjectURL(output.src) // free memory
    }
}

function dropHandler(ev) {
    ev.preventDefault();
    const files = [...ev.dataTransfer.items]
        .map((item) => item.getAsFile())
        .filter((file) => file);
    displayImage(files[0]);
    addImageToInput(files[0]);
}

function addImageToInput(file) {
    let dataTransfer = new DataTransfer();
    dataTransfer.items.add(file);
    imageForm.files = dataTransfer.files
}

function displayImage(file) {
    if(file.type.startsWith("image/")) {
        previewImage(file)
    }
}

const dropzone = document.getElementById('dropzone')
dropzone.addEventListener('drop', dropHandler)

window.addEventListener('drop', (e) => {
    if ([...e.dataTransfer.items].some((item) => item.kind === "file")) {
        e.preventDefault();
    }
})

dropzone.addEventListener("dragover", (e) => {
  const fileItems = [...e.dataTransfer.items].filter(
    (item) => item.kind === "file",
  );
  if (fileItems.length > 0) {
    e.preventDefault();
    if (fileItems.some((item) => item.type.startsWith("image/"))) {
        console.log('copied')
      e.dataTransfer.dropEffect = "copy";
    } else {
      e.dataTransfer.dropEffect = "none";
    }
  }
});

window.addEventListener("dragover", (e) => {
  const fileItems = [...e.dataTransfer.items].filter(
    (item) => item.kind === "file",
  );
  if (fileItems.length > 0) {
    e.preventDefault();
    if (!dropzone.contains(e.target)) {
      e.dataTransfer.dropEffect = "none";
    }
  }
});