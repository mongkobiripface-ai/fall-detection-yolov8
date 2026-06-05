function showPage(pageId, button) {

  document.querySelectorAll(".page")
    .forEach(page => {
      page.classList.remove("active-page");
    });

  document.querySelectorAll(".menu")
    .forEach(menu => {
      menu.classList.remove("active");
    });

  document.getElementById(pageId)
    .classList.add("active-page");

  button.classList.add("active");
}


// =========================
// CAMERA MODE
// =========================

async function setCameraMode() {

  try {

    const placeholder =
      document.getElementById("placeholder");

    if (placeholder) {
      placeholder.style.display = "none";
    }

    const response = await fetch("/set_mode", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        mode: "camera"
      })
    });

    const data = await response.json();

    console.log("Camera Mode:", data);

    reloadVideo();

  } catch (error) {
    console.log("Camera error:", error);
  }
}


// =========================
// VIDEO MODE
// =========================

async function setVideoMode(videoPath) {

  try {

    const placeholder =
      document.getElementById("placeholder");

    if (placeholder) {
      placeholder.style.display = "none";
    }

    const response = await fetch("/set_mode", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        mode: "video",
        video: videoPath
      })
    });

    const data = await response.json();

    console.log("Video Mode:", data);

    reloadVideo();

  } catch (error) {
    console.log("Video error:", error);
  }
}


// =========================
// RELOAD STREAM
// =========================

function reloadVideo() {

  const img =
    document.getElementById("videoStream");

  img.src = "";

  setTimeout(() => {

    img.src =
      "/video_feed?t=" +
      new Date().getTime();

  }, 300);
}


// =========================
// UPDATE STATUS
// =========================

async function updateStatus() {

  try {

    const response =
      await fetch("/status");

    const data =
      await response.json();

    document.getElementById("statusText")
      .innerText = data.status;

    document.getElementById("cameraText")
      .innerText = data.camera;

    document.getElementById("angleText")
      .innerText = data.angle;

    document.getElementById("ratioText")
      .innerText = data.ratio;

    document.getElementById("countText")
      .innerText = data.fall_count;

    const fpsText =
      document.getElementById("fpsText");

    if (fpsText) {
      fpsText.innerText = data.fps;
    }

    const lastAlertText =
      document.getElementById("lastAlertText");

    if (lastAlertText) {
      lastAlertText.innerText = data.last_alert;
    }

    const card =
      document.getElementById("statusCard");

    if (data.status === "FALL DETECTED") {

      card.classList.add("fall");

    } else {

      card.classList.remove("fall");
    }

  } catch (error) {

    console.log("Status Error:", error);
  }
}


// =========================
// AUTO UPDATE
// =========================

setInterval(updateStatus, 1000);

updateStatus();

console.log("AI Surveillance Dashboard Running...");