(function () {
    "use strict";

    function getCookie(name) {
        const value = `; ${document.cookie}`;
        const parts = value.split(`; ${name}=`);
        if (parts.length === 2) {
            return parts.pop().split(";").shift();
        }
        return "";
    }

    function createMessageBubble(role, text) {
        const wrapper = document.createElement("div");
        wrapper.className =
            role === "user"
                ? "sge-chat-bubble sge-chat-bubble-user"
                : "sge-chat-bubble sge-chat-bubble-assistant";

        const header = document.createElement("div");
        header.className =
            role === "user"
                ? "small fw-semibold text-white-50 mb-1"
                : "small fw-semibold text-primary mb-1";
        header.textContent = role === "user" ? "Você" : "Assistente SGE";

        const body = document.createElement("div");
        body.className = "sge-chat-text";
        body.textContent = text;

        wrapper.appendChild(header);
        wrapper.appendChild(body);
        return wrapper;
    }

    function createLoadingBubble() {
        const wrapper = document.createElement("div");
        wrapper.className = "sge-chat-bubble sge-chat-bubble-assistant";
        wrapper.innerHTML =
            '<div class="d-flex align-items-center gap-2 text-muted small">' +
            '<span class="spinner-border spinner-border-sm text-primary" role="status" aria-hidden="true"></span>' +
            "<span>Consultando o assistente pedagógico...</span>" +
            "</div>";
        return wrapper;
    }

    function initChatContainer(container) {
        const endpoint = container.dataset.endpoint;
        const messagesEl = container.querySelector("[data-ai-messages]");
        const formEl = container.querySelector("[data-ai-form]");
        const inputEl = container.querySelector("[data-ai-input]");
        const submitEl = container.querySelector("[data-ai-submit]");
        const errorEl = container.querySelector("[data-ai-error]");
        const clearBtnSelector = container.dataset.clearBtn;
        const clearBtn = clearBtnSelector
            ? document.querySelector(clearBtnSelector)
            : container.querySelector("[data-ai-clear]");

        if (!endpoint || !messagesEl || !formEl || !inputEl || !submitEl) {
            return;
        }

        const initialMarkup = messagesEl.innerHTML;

        function scrollToBottom() {
            messagesEl.scrollTop = messagesEl.scrollHeight;
        }

        function showError(msg) {
            if (!errorEl) return;
            errorEl.textContent = msg;
            errorEl.classList.remove("d-none");
        }

        function hideError() {
            if (!errorEl) return;
            errorEl.textContent = "";
            errorEl.classList.add("d-none");
        }

        function setBusy(busy) {
            inputEl.disabled = busy;
            submitEl.disabled = busy;
        }

        async function sendMessage(messageText) {
            const trimmed = messageText.trim();
            if (!trimmed) return;

            hideError();
            messagesEl.appendChild(createMessageBubble("user", trimmed));
            inputEl.value = "";
            scrollToBottom();

            const loadingBubble = createLoadingBubble();
            messagesEl.appendChild(loadingBubble);
            scrollToBottom();
            setBusy(true);

            const csrfInput = formEl.querySelector('input[name="csrfmiddlewaretoken"]');
            const csrfToken = (csrfInput && csrfInput.value) || getCookie("csrftoken");

            try {
                const response = await fetch(endpoint, {
                    method: "POST",
                    credentials: "same-origin",
                    headers: {
                        "Content-Type": "application/json",
                        "X-CSRFToken": csrfToken,
                    },
                    body: JSON.stringify({ message: trimmed }),
                });

                const data = await response.json().catch(() => ({}));
                loadingBubble.remove();

                if (!response.ok) {
                    showError(
                        data.detail ||
                            "Não foi possível obter resposta do assistente. Tente novamente."
                    );
                    return;
                }

                messagesEl.appendChild(
                    createMessageBubble("assistant", data.reply || "Sem resposta.")
                );
                scrollToBottom();
            } catch (err) {
                loadingBubble.remove();
                showError("Erro de conexão com o servidor ao consultar o assistente.");
            } finally {
                setBusy(false);
                inputEl.focus();
            }
        }

        formEl.addEventListener("submit", function (event) {
            event.preventDefault();
            sendMessage(inputEl.value);
        });

        container.querySelectorAll("[data-ai-suggestion]").forEach(function (btn) {
            btn.addEventListener("click", function () {
                const prompt = btn.getAttribute("data-ai-suggestion") || "";
                inputEl.value = prompt;
                inputEl.focus();
            });
        });

        if (clearBtn) {
            clearBtn.addEventListener("click", function () {
                messagesEl.innerHTML = initialMarkup;
                hideError();
                inputEl.focus();
            });
        }
    }

    document.addEventListener("DOMContentLoaded", function () {
        document.querySelectorAll("[data-ai-chat]").forEach(initChatContainer);
    });
})();
