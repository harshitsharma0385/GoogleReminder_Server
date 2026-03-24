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

        // 🔥 Google API returns data.items
        if (!data.items || data.items.length === 0) {
            container.innerHTML = "No reminders";
            return;
        }

        data.items.forEach(event => {
            const div = document.createElement("div");
            div.className = "event";

            let dateTime = "";

            if (event.start?.dateTime) {
                const d = new Date(event.start.dateTime);
                dateTime = d.toLocaleString();
            } else {
                dateTime = event.start?.date; // all-day event
            }

            div.innerHTML = `
                <b>${event.summary || "No Title"}</b><br/>
                ${dateTime}
            `;

            container.appendChild(div);
        });

    } catch (err) {
        console.error(err);
    }
}

// ➕ ADD EVENT (NEW)
async function addEvent() {
    const title = document.getElementById("title").value;
    const date = document.getElementById("date").value;
    const time = document.getElementById("time").value;

    if (!title || !date) {
        alert("Please enter title and date");
        return;
    }

    let start, end, isAllDay;

    if (time) {
        // ⏰ timed event
        start = `${date}T${time}:00`;
        end = `${date}T${time}:00`;
        isAllDay = false;
    } else {
        // 📅 all-day event
        start = date;
        end = date;
        isAllDay = true;
    }

    try {
        const res = await fetch(`${API_URL}/add-event`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title,
                start,
                end,
                isAllDay
            })
        });

        const data = await res.json();
        console.log(data);

        alert("Event Added!");

        // clear inputs
        document.getElementById("title").value = "";
        document.getElementById("date").value = "";
        document.getElementById("time").value = "";

        loadEvents(); // refresh events

    } catch (err) {
        console.error(err);
    }
}

// 🚀 Run only on dashboard
if (window.location.pathname.includes("dashboard")) {
    loadEvents();
}