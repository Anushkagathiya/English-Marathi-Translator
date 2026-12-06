async function translateText() {
    let englishText = document.getElementById("englishText").value;

    if (englishText.trim() === "") {
        alert("Please enter English text.");
        return;
    }

    document.getElementById("marathiText").innerText = "Translating...";

    try {
        const response = await fetch("/translate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: englishText
            })
        });

        const data = await response.json();

        if (data.success) {
            document.getElementById("marathiText").innerText = data.hindi;
        } else {
            document.getElementById("marathiText").innerText =
                "Error: " + data.message;
        }

    } catch (error) {
        document.getElementById("marathiText").innerText =
            "Something went wrong. Please check Flask server.";
        console.error(error);
    }
}