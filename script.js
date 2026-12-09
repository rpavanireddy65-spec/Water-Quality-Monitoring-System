async function checkWater() {

    const status = document.getElementById("status");
    const message = document.getElementById("message");

    status.innerText = "Analyzing...";
    message.innerText = "Please wait.";

    try {

        const response = await fetch("http://127.0.0.1:5000/api/water");

        const data = await response.json();

        document.getElementById("ph").innerText =
            data.ph;

        document.getElementById("turbidity").innerText =
            data.turbidity + " NTU";

        document.getElementById("tds").innerText =
            data.tds + " mg/L";

        document.getElementById("temperature").innerText =
            data.temperature + " °C";

        status.innerText = data.status;
        message.innerText = data.message;

        if (data.status === "Potentially Abnormal") {
            status.style.color = "red";
            alert("Warning! Abnormal water quality readings detected.");
        } else {
            status.style.color = "green";
        }

    } catch (error) {

        status.innerText = "Connection Error";
        message.innerText =
            "Unable to connect to Python server. Please start app.py.";

    }
}