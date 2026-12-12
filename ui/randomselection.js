const gamename = document.getElementById('game-name')
const p = document.getElementById('message')
const btn = document.getElementById('Selection')

function randSelection() {
    fetch("http://127.0.0.1:8810/select_game")
        .then(response => {
            if (response.status === 404) {
                throw new Error("No unplayed games available!");
            }
            if (!response.ok) {
                throw new Error("Something went wrong: " + response.status);
            }
            return response.json();
        })
        .then(data => {
            const name = data.name;
            const platform = data.platform;
            const genre = data.genre;

            gamename.innerText = name;
            p.innerText = "Your Platform is: " + platform + " and the genre is: " + genre;
        })
        .catch(error => {
            gamename.innerText = "No game available!";
            p.innerText = error.message;
        });
}

btn.onclick = randSelection;
