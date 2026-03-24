const API_URL = "https://googlereminder-server.onrender.com";

// 🔐 Login
function login() {
    window.location.href = `${API_URL}/login`;
}

// 📥 Fetch events
async function loadEvents() {
    try {
        const res = await fetch(`${API_URL}/events`);
        const data = await res.json();

        const container = document.getElementById("events");

        if (!container) return;

        container.innerHTML = "";

        if (data.length === 0) {
            container.innerHTML = "No reminders";
            return;
        }

        data.forEach(event => {
            const div = document.createElement("div");
            div.className = "event";

            div.innerHTML = `
                <b>${event.title}</b><br/>
                ${event.time} | ${event.date}
            `;

            container.appendChild(div);
        });

    } catch (err) {
        console.error(err);
    }
}

// Run only on dashboard
if (window.location.pathname.includes("dashboard")) {
    loadEvents();
}