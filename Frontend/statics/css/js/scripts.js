// You can add interactivity later if needed
console.log("Price Tracker JS Loaded");

// Example: simple row click highlight
document.addEventListener("DOMContentLoaded", () => {
    const rows = document.querySelectorAll("#products-table tbody tr");
    rows.forEach(row => {
        row.addEventListener("mouseenter", () => {
            row.style.backgroundColor = "#d0e7ff";
        });
        row.addEventListener("mouseleave", () => {
            row.style.backgroundColor = "";
        });
    });
});
