console.log("Chat JS Loaded");
console.log("ROOM_NAME =", ROOM_NAME);
const chatSocket = new WebSocket(
    'ws://'
    + window.location.host
    + '/ws/chat/'
    + ROOM_NAME
    + '/'
);

chatSocket.onmessage = function(e){

    const data = JSON.parse(e.data);

    if(data.message){

        document
        .getElementById("chat-log")
        .innerHTML += `

        <div class="message sent">

            <div class="bubble">

                ${data.message}

                <div class="seen">
                    ✓✓
                </div>

            </div>

        </div>
        `;
    }

    if(data.typing){

        document
        .getElementById(
            "typing-indicator"
        )
        .innerHTML =
        "Typing...";
    }
};

document.getElementById(
    "chat-message-submit"
).onclick = function () {

    alert("Send button works!");
    const input =
        document.getElementById(
            "chat-message-input"
        );

    const message =
        input.value;

    chatSocket.send(
        JSON.stringify({
            message: message
        })
    );

    input.value = "";
};

document.getElementById(
    "chat-message-input"
)
.addEventListener(
    "keyup",
    function(){

        chatSocket.send(
            JSON.stringify({
                typing: true
            })
        );
    }
);

document.getElementById(
    "emoji-btn"
)
.onclick = function(){

    document.getElementById(
        "chat-message-input"
    )
    .value += "😊";
};