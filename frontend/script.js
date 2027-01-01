
const API = "/api/movies";

const fields = [
    "movie_id",
    "movie_name",
    "release_date",
    "director",
    "cast_members",
    "budget",
    "duration",
    "rating"
];

function getFormData() {
    const data = {};

    fields.forEach(field => {
        data[field] = document.getElementById(field).value;
    });

    return data;
}

async function loadMovies() {
    const response = await fetch(API);
    displayMovies(await response.json());
}

function displayMovies(movies) {
    const list = document.getElementById("movieList");
    list.innerHTML = "";

    movies.forEach(movie => {
        const div = document.createElement("div");
        div.className = "movie";

        const details = document.createElement("p");
        details.textContent =
            `${movie.movie_name} | Director: ${movie.director} | Rating: ${movie.rating}`;

        const edit = document.createElement("button");
        edit.textContent = "Edit";
        edit.onclick = () => editMovie(movie);

        const remove = document.createElement("button");
        remove.textContent = "Delete";
        remove.onclick = () => deleteMovie(movie.id);

        div.append(details, edit, remove);
        list.appendChild(div);
    });
}

document.getElementById("movieForm")
.addEventListener("submit", async event => {
    event.preventDefault();

    const id = document.getElementById("recordId").value;

    const response = await fetch(
        id ? `${API}/${id}` : API,
        {
            method: id ? "PUT" : "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(getFormData())
        }
    );

    if (!response.ok) {
        alert("Unable to save movie");
        return;
    }

    alert("Movie saved successfully!");
    clearForm();
    loadMovies();
});

function editMovie(movie) {
    document.getElementById("recordId").value = movie.id;

    fields.forEach(field => {
        document.getElementById(field).value = movie[field] || "";
    });
}

async function deleteMovie(id) {
    if (!confirm("Delete this movie?")) return;

    const response = await fetch(`${API}/${id}`, {
        method: "DELETE"
    });

    if (!response.ok) {
        alert("Unable to delete movie");
        return;
    }

    loadMovies();
}

async function searchMovies() {
    const keyword = document.getElementById("search").value;

    const response = await fetch(
        `${API}/search?q=${encodeURIComponent(keyword)}`
    );

    displayMovies(await response.json());
}

function clearForm() {
    document.getElementById("movieForm").reset();
    document.getElementById("recordId").value = "";
}

loadMovies();

