
const videoPlayer = document.getElementById("videoPlayer");
const videoTitle = document.getElementById("videoTitle");
const videoList = document.getElementById("videoList");
const videoUpload = document.getElementById("videoUpload");
const searchInput = document.getElementById("searchInput");

let videos = [];

videoUpload.addEventListener("change", function () {
    const files = Array.from(this.files);

    files.forEach(file => {
        const videoURL = URL.createObjectURL(file);

        videos.push({
            name: file.name,
            url: videoURL
        });
    });

    displayVideos(videos);
    this.value = "";
});

function displayVideos(videoArray) {
    videoList.innerHTML = "";

    videoArray.forEach(video => {
        const card = document.createElement("div");
        card.className = "video-card";

        const title = document.createElement("h3");
        title.textContent = video.name;

        const button = document.createElement("button");
        button.textContent = "Play Video";

        button.addEventListener("click", () => {
            playVideo(video);
        });

        card.appendChild(title);
        card.appendChild(button);

        videoList.appendChild(card);
    });
}

function playVideo(video) {
    videoPlayer.src = video.url;
    videoTitle.textContent = video.name;
    videoPlayer.play();
}

searchInput.addEventListener("input", function () {
    const keyword = this.value.toLowerCase();

    const filteredVideos = videos.filter(video =>
        video.name.toLowerCase().includes(keyword)
    );

    displayVideos(filteredVideos);
});
