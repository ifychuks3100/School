// ======================================
// 1. HAMBURGER MENU
// ======================================

const menuButton = document.querySelector(".btn");
const navigation = document.querySelector("#navigation");

menuButton.addEventListener("click", () => {

    navigation.classList.toggle("show");

    if (menuButton.textContent === "☰" && navigation.classList.contains("show")) {
        menuButton.textContent = "✕";
    } else {
        menuButton.textContent = "☰";
    }

    const isOpen = navigation.classList.contains("show");

    menuButton.setAttribute("aria-expanded", isOpen); 

    menuButton.setAttribute(
        "aria-label",
        isOpen ? "Close navigation menu" : "Open navigation menu"
    );
    const menuBtn = document.querySelector("#menuBtn");
});


// ======================================
// 2. FOOTER INFORMATION
// ======================================

const currentYear = document.querySelector("#current-year");

const lastModified = document.querySelector("#last-modified");

if (currentYear) {
    currentYear.textContent = new Date().getFullYear();
}

if (lastModified) {
    lastModified.textContent = document.lastModified;
}