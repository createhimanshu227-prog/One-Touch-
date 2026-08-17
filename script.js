
let total = 10 * 60;
let timer;
let running = false;

function formatTime(s) {
    let m = Math.floor(s / 60);
    let sec = s % 60;
    return `${m}:${sec < 10 ? '0' : ''}${sec}`;
}

function start() {
    if (running) return;
    running = true;

    document.getElementById("lock").style.display = "flex";
    document.getElementById("status").innerText = "> focus session started....";

    timer = setInterval(() => {
        total--;
        document.getElementById("time").innerText = formatTime(total);

        if (total <= 0) {
            clearInterval(timer);
            finish();
        }
    }, 1000);
}

function finish() {
    running = false;
    document.getElementById("lock").innerHTML =
        '<div class="glitch">MISSION COMPLETE</div>';
    document.getElementById("status").innerText = "> Session Completed Successfully";
}