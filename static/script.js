async function checkDomain() {

    const domain = document.getElementById("domain").value;

    if (!domain) {

        alert("Please enter domain");

        return;
    }

    const response = await fetch("/check-domain", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            domain: domain
        })
    });

    const data = await response.json();

    const result = document.getElementById("result");

    if (data.available) {

        result.innerHTML = `
            <h2 class="available">
                ✅ Domain Available
            </h2>

            <a
                href="https://www.namecheap.com/domains/registration/results/?domain=${domain}"
                target="_blank"
            >
                <button class="purchase-btn">
                    Purchase Now
                </button>
            </a>
        `;

    } else {

        result.innerHTML = `
            <h2 class="not-available">
                ❌ Domain Not Available
            </h2>

            <button
                class="listen-btn"
                onclick="listenDomain('${domain}')"
            >
                Listen
            </button>
        `;
    }
}


async function listenDomain(domain) {

    const response = await fetch("/listen", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            domain: domain
        })
    });

    const data = await response.json();

    alert(data.message);
}