
const game_container = document.getElementById('game-container')

function loadGames() {


    fetch("http://127.0.0.1:8810/list_all_games")
        .then(response => response.json())
        .then(data => {
            game_container.innerHTML = ''
            for (const game of data) {

                const card = document.createElement('div');
                card.classList.add('mycard')
                const name = document.createElement('h3');
                const status = document.createElement('h4')
                const platform = document.createElement('h4')
                const genre = document.createElement('h4')

                name.textContent = game.name;
                status.textContent = game.status;
                platform.textContent = game.platform;
                genre.textContent = game.genre;


                card.append(name)
                card.append(status)
                card.append(platform)
                card.append(genre)

                game_container.append(card)
            }
        });

}

loader = document.getElementById('loader');
loader.onclick = loadGames;
