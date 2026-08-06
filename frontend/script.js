const BASE_URL = "http://127.0.0.1:8000";

const uploadStatus = document.getElementById("uploadStatus");
const answerBox = document.getElementById("answer");
const pagesBox = document.getElementById("pages");


// -------------------------
// Upload PDF
// -------------------------

async function uploadPDF() {

    const fileInput = document.getElementById("pdfFile");

    if (fileInput.files.length === 0) {

        uploadStatus.className = "error";
        uploadStatus.innerText = "Please select a PDF.";

        return;
    }

    const file = fileInput.files[0];

    const formData = new FormData();

    formData.append("file", file);

    uploadStatus.className = "loading";
    uploadStatus.innerText = "Uploading PDF...";

    try {

        const response = await fetch(

            `${BASE_URL}/upload/`,

            {

                method: "POST",

                body: formData

            }

        );

        const data = await response.json();

        if (!response.ok) {

            throw new Error(data.detail || "Upload failed");

        }

        uploadStatus.className = "success";

        uploadStatus.innerHTML = `
            ✅ Upload Successful <br>
            File : ${data.file_name}<br>
            Pages : ${data.pages}<br>
            Chunks : ${data.chunks}
        `;

    }

    catch (error) {

        uploadStatus.className = "error";

        uploadStatus.innerText = error.message;

    }

}


// -------------------------
// Ask Question
// -------------------------

async function askQuestion() {

    const question = document
        .getElementById("question")
        .value
        .trim();

    if (question === "") {

        alert("Enter a question.");

        return;

    }

    answerBox.innerHTML = "Thinking...";

    pagesBox.innerHTML = "--";

    try {

        const response = await fetch(

            `${BASE_URL}/chat/`,

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    question: question

                })

            }

        );

        const data = await response.json();

        if (!response.ok) {

            throw new Error(data.detail || "Unable to answer");

        }

        answerBox.innerHTML = data.answer;

        if (data.pages.length > 0) {

            pagesBox.innerHTML = data.pages.join(", ");

        }

        else {

            pagesBox.innerHTML = "No Source";

        }

    }

    catch (error) {

        answerBox.innerHTML = error.message;

        pagesBox.innerHTML = "--";

    }

}