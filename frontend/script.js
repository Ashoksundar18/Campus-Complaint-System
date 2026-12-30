const form = document.getElementById("complaintForm");

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const complaint = {

        student_name: document.getElementById("student_name").value,

        roll_number: document.getElementById("roll_number").value,

        category: document.getElementById("category").value,

        description: document.getElementById("description").value

    };

    try {

        const response = await fetch("/api/complaints", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(complaint)

        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error);
            return;
        }

        alert("Complaint submitted successfully!");

        form.reset();

        loadComplaints();

    }
    catch (error) {

        alert("Unable to connect to server.");

    }

});


async function loadComplaints() {

    try {

        const response = await fetch("/api/complaints");

        const complaints = await response.json();

        const list = document.getElementById("complaintList");

        list.innerHTML = "";

        complaints.forEach(c => {

            list.innerHTML += `

                <div class="complaint">

                    <h3>${escapeHTML(c.student_name)}</h3>

                    <p>Roll Number: ${escapeHTML(c.roll_number)}</p>

                    <p>Category: ${escapeHTML(c.category)}</p>

                    <p>Description: ${escapeHTML(c.description)}</p>

                    <p class="status">Status: ${escapeHTML(c.status)}</p>

                    <p>Date: ${escapeHTML(c.created_at)}</p>

                    <button onclick="updateStatus(${c.id}, 'In Progress')">
                        In Progress
                    </button>

                    <button onclick="updateStatus(${c.id}, 'Resolved')">
                        Resolve
                    </button>

                    <button onclick="deleteComplaint(${c.id})">
                        Delete
                    </button>

                </div>

            `;

        });

        loadStats(complaints);

    }
    catch (error) {

        console.log("Error loading complaints:", error);

    }

}


function loadStats(complaints) {

    document.getElementById("total").innerText = complaints.length;

    document.getElementById("pending").innerText =
        complaints.filter(c => c.status === "Pending").length;

    document.getElementById("resolved").innerText =
        complaints.filter(c => c.status === "Resolved").length;

}


async function updateStatus(id, status) {

    const response = await fetch(`/api/complaints/${id}/status`, {

        method: "PATCH",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({ status: status })

    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    alert("Complaint status updated!");

    loadComplaints();

}


async function deleteComplaint(id) {

    if (!confirm("Are you sure you want to delete this complaint?")) {
        return;
    }

    const response = await fetch(`/api/complaints/${id}`, {

        method: "DELETE"

    });

    if (response.ok) {

        alert("Complaint deleted!");

        loadComplaints();

    }

}


function escapeHTML(value) {

    return String(value).replace(/[&<>"']/g, function (char) {

        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        }[char];

    });

}


loadComplaints();