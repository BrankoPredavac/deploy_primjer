const html = document.documentElement;
const button = document.getElementById("theme-toggle");
const media = window.matchMedia("(prefers-color-scheme: dark)");

let mode = "auto";

function getSystemTheme() {
    return media.matches ? "dark" : "light";
}

function applyTheme() {
    const activeTheme = mode === "auto" ? getSystemTheme() : mode;

    html.setAttribute("data-theme", activeTheme);
    button.setAttribute("data-mode", mode);

    if (mode === "auto") {
        button.setAttribute("aria-label", "Tema prati sustav");
        button.setAttribute("title", "Tema prati sustav");
    } else if (mode === "light") {
        button.setAttribute("aria-label", "Light tema");
        button.setAttribute("title", "Light tema");
    } else {
        button.setAttribute("aria-label", "Dark tema");
        button.setAttribute("title", "Dark tema");
    }
}

button.addEventListener("click", () => {
    if (mode === "auto") {
        mode = "light";
    } else if (mode === "light") {
        mode = "dark";
    } else {
        mode = "auto";
    }

    applyTheme();
});

media.addEventListener("change", () => {
    if (mode === "auto") {
        applyTheme();
    }
});

applyTheme();
