const theme = document.getElementById("theme");
const systemTheme = window.matchMedia("(prefers-color-scheme: dark)");

function applyTheme() {
    const preferred = systemTheme.matches ? "dark" : "light";
    document.documentElement.dataset.bsTheme = theme.value === "auto" ? preferred : theme.value;
}

theme.value = localStorage.getItem("travel-blog-theme") || "auto";
theme.addEventListener("change", () => {
    localStorage.setItem("travel-blog-theme", theme.value);
    applyTheme();
});
systemTheme.addEventListener("change", applyTheme);
applyTheme();

document.getElementById("year").textContent = new Date().getFullYear();
