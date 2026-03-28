const container = document.getElementById("news-container");

// Load news
function loadCategory(category) {
    container.innerHTML = "<p>Loading...</p>";

    fetch(`http://127.0.0.1:5000/news?category=${category}`)
        .then(res => res.json())
        .then(data => {
            container.innerHTML = "";

            data.forEach(article => {
                const div = document.createElement("div");
                div.className = "card";

                div.innerHTML = `
                    <h3>${article.title}</h3>
                    <p>${article.summary.substring(0, 120)}...</p>
                    <button class="listen" onclick="playAudio(\`${article.summary}\`)">
                        🔊 Listen
                    </button>
                `;

                container.appendChild(div);
            });
        });
}

// Audio
async function playAudio(text) {
    const speed = document.getElementById("speed").value;

    const res = await fetch("http://127.0.0.1:5000/speak", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ text })
    });

    const blob = await res.blob();
    const url = URL.createObjectURL(blob);

    const audio = new Audio(url);
    audio.playbackRate = speed;
    audio.play();
}

// Dark mode
function toggleDarkMode() {
    document.body.classList.toggle("dark");
}

loadCategory("general");