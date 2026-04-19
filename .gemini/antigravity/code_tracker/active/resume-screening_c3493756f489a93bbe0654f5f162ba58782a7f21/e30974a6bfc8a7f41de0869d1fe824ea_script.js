Ì8console.log("ğŸ› ï¸ script.js is being executed...");

function uploadResume(droppedFile) {
  const fileInput = document.getElementById("resumeFile");
  const fileNameDisplay = document.getElementById("fileName");
  const resumeSkills = document.getElementById("resumeSkills");
  const uploadArea = document.getElementById("uploadArea");
  const successBadge = document.getElementById("uploadSuccess");
  const uploadIcon = document.getElementById("uploadIcon");

  const file = droppedFile || (fileInput.files.length > 0 ? fileInput.files[0] : null);
  if (!file) return;

  console.log("ğŸ“¤ Uploading file:", file.name);

  // Reset UI
  successBadge.classList.add("hidden");
  uploadArea.classList.remove("border-green-500", "bg-green-900/20", "border-red-500", "bg-red-900/20");
  uploadIcon.textContent = "upload_file";
  uploadIcon.classList.remove("text-green-400", "text-red-400", "text-yellow-400");
  uploadIcon.classList.add("text-slate-500");

  fileNameDisplay.textContent = "Parsing " + file.name + "...";
  uploadArea.classList.add("opacity-50", "pointer-events-none");

  const formData = new FormData();
  formData.append("file", file);

  fetch("/resumes/upload", {
    method: "POST",
    body: formData
  })
    .then(res => {
      if (!res.ok) throw new Error("Upload Failed (HTTP " + res.status + ")");
      return res.json();
    })
    .then(data => {
      uploadArea.classList.remove("opacity-50", "pointer-events-none");
      console.log("âœ… Parse Success:", data);

      if (data.skills && data.skills.trim().length > 0) {
        resumeSkills.value = data.skills;
        fileNameDisplay.textContent = file.name + " (Keywords Found)";

        // âœ… Auto-populate experience if detected
        if (data.experience > 0) {
          document.getElementById("experience").value = data.experience;
          console.log("ğŸ“ˆ Experience Detected:", data.experience, "years");
        }

        // Show Success
        successBadge.classList.remove("hidden");
        uploadArea.classList.add("border-green-500", "bg-green-900/20");
        uploadIcon.textContent = "check_circle";
        uploadIcon.classList.remove("text-slate-500");
        uploadIcon.classList.add("text-green-400");
      } else {
        fileNameDisplay.textContent = "No keywords found in " + file.name;
        uploadIcon.textContent = "warning";
        uploadIcon.classList.add("text-yellow-400");
        successBadge.classList.remove("hidden");
        // Clear textarea if no skills found to avoid confusion
        resumeSkills.value = "";
      }
    })
    .catch(err => {
      uploadArea.classList.remove("opacity-50", "pointer-events-none");
      console.error("âŒ Upload error:", err);
      showError("Upload Error: " + err.message);
      fileNameDisplay.textContent = "Select or Drop Resume";
      uploadIcon.textContent = "error";
      uploadIcon.classList.add("text-red-400");
    });
}

// âœ… Setup Drag and Drop
document.addEventListener("DOMContentLoaded", () => {
  console.log("ğŸš€ Resume Matcher UI Loaded");
  const dropZone = document.querySelector('label[for="resumeFile"]');
  if (!dropZone) return;

  ["dragenter", "dragover", "dragleave", "drop"].forEach(eventName => {
    dropZone.addEventListener(eventName, e => {
      e.preventDefault();
      e.stopPropagation();
    }, false);
  });

  ["dragenter", "dragover"].forEach(eventName => {
    dropZone.addEventListener(eventName, () => {
      dropZone.classList.add("border-blue-500", "bg-slate-700");
    }, false);
  });

  ["dragleave", "drop"].forEach(eventName => {
    dropZone.addEventListener(eventName, () => {
      dropZone.classList.remove("border-blue-500", "bg-slate-700");
    }, false);
  });

  dropZone.addEventListener("drop", e => {
    const dt = e.dataTransfer;
    const files = dt.files;
    if (files.length > 0) {
      uploadResume(files[0]);
    }
  }, false);
});

function checkMatch() {
  const resumeSkills = document.getElementById("resumeSkills").value.trim();
  const experience = document.getElementById("experience").value;
  const jobRole = document.getElementById("jobRole").value;

  const errorMsg = document.getElementById("errorMsg");
  errorMsg.classList.add("hidden");
  errorMsg.textContent = "";

  // âœ… Validation
  if (!resumeSkills) {
    return showError("Please enter or upload resume skills");
  }

  if (!experience || Number(experience) < 0) {
    return showError("Please enter valid experience");
  }

  if (!jobRole) {
    return showError("Please select a job role");
  }

  const requestBody = {
    resumeSkills: resumeSkills,
    experience: Number(experience),
    jobRole: jobRole
  };

  console.log("ğŸ” Checking match for:", jobRole);

  fetch("/match/manual", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(requestBody)
  })
    .then(res => {
      if (!res.ok) throw new Error("Match check failed");
      return res.json();
    })
    .then(data => {
      console.log("ğŸ“Š Match Result:", data);
      document.getElementById("resultSection").classList.remove("hidden");

      const statusBadge = document.getElementById("statusBadge");
      const matchScore = document.getElementById("matchScore");
      const matchedSkillsDiv = document.getElementById("matchedSkills");
      const missingSkillsDiv = document.getElementById("missingSkills");
      const jobTitle = document.getElementById("jobTitle");

      // Status
      statusBadge.textContent = data.status;
      statusBadge.className =
        "px-3 py-1 rounded-full text-xs font-bold " +
        (data.status === "ACCEPTED" ? "accepted" : "rejected");

      // Match %
      matchScore.textContent = Math.round(data.matchPercentage || 0) + "%";

      // Detailed status info
      let statusInfo = "Match for " + data.jobTitle;
      if (data.status === "REJECTED") {
        if (data.matchPercentage >= 60 && !data.experienceMatch) {
          statusInfo += " â€¢ Rejected: Insufficient Experience";
        } else if (data.matchPercentage < 60) {
          statusInfo += " â€¢ Rejected: Skills Mismatch (< 60%)";
        }
      }
      jobTitle.textContent = statusInfo;

      matchedSkillsDiv.innerHTML = data.matchedSkills
        .map(skill => `<span class="skill-chip">${skill}</span>`)
        .join("");

      missingSkillsDiv.innerHTML = data.missingSkills
        .map(skill => `<span class="skill-chip">${skill}</span>`)
        .join("");

      // Scroll to result
      document.getElementById("resultSection").scrollIntoView({ behavior: 'smooth' });
    })
    .catch(err => {
      console.error("Match error:", err);
      showError("Unable to connect to server. Ensure the app is running.");
    });
}

// ğŸ”´ Error helper
function showError(message) {
  const errorMsg = document.getElementById("errorMsg");
  errorMsg.textContent = message;
  errorMsg.classList.remove("hidden");
}

// âœ… Explicitly make functions global for inline HTML handlers
window.uploadResume = uploadResume;
window.checkMatch = checkMatch;
:*cascade08:P *cascade08P[*cascade08[ *cascade08Ù*cascade08Ùİ *cascade08İä*cascade08äå *cascade08åø*cascade08ø‘ *cascade08‘’*cascade08’• *cascade08•–*cascade08–© *cascade08©±*cascade08±² *cascade08²Ç *cascade08ÇÎ *cascade08Îƒ*cascade08ƒü *cascade08üŸ*cascade08Ÿü *cascade08üŸ*cascade08ŸÏ *cascade08ÏÒ *cascade08Òü *cascade08ü*cascade08• *cascade08•Ó *cascade08Ó›	*cascade08›	Ÿ	 *cascade08Ÿ	ª	 *cascade08ª	ª	*cascade08ª	ÿ	 *cascade08ÿ	¦
 *cascade08¦
¬
*cascade08¬
­
 *cascade08­
±
*cascade08±
²
 *cascade08²
¹
*cascade08¹
È
 *cascade08È
Î
*cascade08Î
ß
 *cascade08ß
é
 *cascade08é
ñ
*cascade08ñ
 *cascade08Ò *cascade08Ò‚*cascade08‚Š *cascade08Š™ *cascade08™º*cascade08ºÇ *cascade08Çê *cascade08êì*cascade08ìŸ *cascade08Ÿ£*cascade08£¤ *cascade08¤«*cascade08«¬ *cascade08¬­*cascade08­¿ *cascade08¿¾*cascade08¾Š *cascade08Š‹ *cascade08‹*cascade08 *cascade08•*cascade08•– *cascade08–¤*cascade08¤¥ *cascade08¥Õ*cascade08ÕÖ *cascade08ÖÛ *cascade08Ûá*cascade08áâ *cascade08âã*cascade08ãä *cascade08äæ*cascade08æ® *cascade08®¯ *cascade08¯Ó*cascade08ÓÔ *cascade08Ôä*cascade08äë *cascade08ë *cascade08¡ *cascade08¡§*cascade08§· *cascade08·À *cascade08ÀÊ*cascade08ÊË *cascade08ËÖ *cascade08ÖÜ*cascade08Üİ *cascade08İŞ*cascade08Şß *cascade08ßá*cascade08áã *cascade08ãå *cascade08åğ*cascade08ğñ *cascade08ñ*cascade08‘ *cascade08‘›*cascade08›œ *cascade08œ¦*cascade08¦§ *cascade08§® *cascade08®²*cascade08²³ *cascade08³´*cascade08´µ *cascade08µ»*cascade08»¼ *cascade08¼¾*cascade08¾¿ *cascade08¿Á*cascade08ÁÂ *cascade08ÂĞ*cascade08ĞÒ *cascade08ÒØ*cascade08ØÜ *cascade08Üä*cascade08äå *cascade08åæ*cascade08æç *cascade08çè*cascade08èé *cascade08éì*cascade08ìí*cascade08íô*cascade08ôõ *cascade08õö*cascade08ö÷ *cascade08÷ÿ *cascade08ÿ…*cascade08…† *cascade08†ˆ*cascade08ˆ‰ *cascade08‰*cascade08 *cascade08—*cascade08—¡ *cascade08¡¢*cascade08¢¤ *cascade08¤¦*cascade08¦§ *cascade08§«*cascade08«¯ *cascade08¯²*cascade08²³ *cascade08³¶*cascade08¶· *cascade08·È *cascade08Èç *cascade08ç°*cascade08°¾ *cascade08¾¿ *cascade08¿Ã*cascade08ÃÓ *cascade08Óë *cascade08ëò *cascade08òù *cascade08ùú*cascade08úû *cascade08ûü*cascade08üş *cascade08ş‚*cascade08‚ƒ *cascade08ƒ„ *cascade08„…*cascade08…†*cascade08†‡*cascade08‡Ç *cascade08ÇÛ *cascade08Ûá*cascade08áâ *cascade08âã*cascade08ãä *cascade08äæ*cascade08æ¡ *cascade08¡® *cascade08®… *cascade08…¶*cascade08¶¡ *cascade08¡Ü" *cascade08Ü"æ"*cascade08æ"¸% *cascade08¸%ï%*cascade08ï%”' *cascade08”'ß'*cascade08ß'é' *cascade08é'ñ'*cascade08ñ'‡( *cascade08‡(·(*cascade08·(‡. *cascade08‡.‰.*cascade08‰.•. *cascade08•.—.*cascade08—.. *cascade08.á.*cascade08á.é. *cascade08é.ú.*cascade08ú.û. *cascade08û.ü.*cascade08ü.ı. *cascade08ı.ş.*cascade08ş.ÿ. *cascade08ÿ.‹/*cascade08‹/Œ/ *cascade08Œ/£/*cascade08£/¤/ *cascade08¤/¯/*cascade08¯/²/ *cascade08²/µ/*cascade08µ/¶/ *cascade08¶/·/*cascade08·/¹/ *cascade08¹/Ï/*cascade08Ï/Ô/ *cascade08Ô/Ú/*cascade08Ú/Û/ *cascade08Û/ë/*cascade08ë/í/ *cascade08í/’0*cascade08’0“0 *cascade08“0˜0*cascade08˜0™0 *cascade08™0œ0*cascade08œ00 *cascade080¯0*cascade08¯0´0 *cascade08´0ª1*cascade08ª1²1 *cascade08²1Ë1*cascade08Ë1î3 *cascade08î3ã4*cascade08ã4ö4 *cascade08ö4ù4*cascade08ù4†5 *cascade08†5±5*cascade08±5×5 *cascade08×5ó5*cascade08ó5Â7 *cascade08Â7Ì8*cascade08"(c3493756f489a93bbe0654f5f162ba58782a7f212˜file:///c:/Users/Rathindra/Desktop/Project/Smart%20Resume%20Screening%20&%20Job%20Matching%20System/resume-screening/src/main/resources/static/script.js:tfile:///c:/Users/Rathindra/Desktop/Project/Smart%20Resume%20Screening%20&%20Job%20Matching%20System/resume-screening