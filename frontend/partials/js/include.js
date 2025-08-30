// Load header and footer dynamically
async function loadHeader() {
  const response = await fetch("/static/partials/header.html");
  const content = await response.text();
  document.getElementById("site-header").innerHTML = content;
}

async function loadFooter() {
  const response = await fetch("/static/partials/footer.html");
  const content = await response.text();
  document.getElementById("site-footer").innerHTML = content;
}

document.addEventListener("DOMContentLoaded", () => {
  if (document.getElementById("site-header")) loadHeader();
  if (document.getElementById("site-footer")) loadFooter();
});
