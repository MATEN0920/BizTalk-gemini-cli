document.addEventListener('DOMContentLoaded', () => {
    const originalTextarea = document.getElementById('original-text');
    const currentCharCountSpan = document.getElementById('current-char-count');
    const targetSelectionRadios = document.querySelectorAll('input[name="target"]');
    const convertButton = document.getElementById('convert-button');
    const convertedTextDisplay = document.getElementById('converted-text-display');
    const copyButton = document.getElementById('copy-button');
    const feedbackMessage = document.getElementById('feedback-message');
    const errorMessage = document.getElementById('error-message');

    const API_URL = '/api/convert'; // Backend API endpoint

    // --- Character Counter Logic ---
    originalTextarea.addEventListener('input', () => {
        const currentLength = originalTextarea.value.length;
        currentCharCountSpan.textContent = currentLength;
        // Optionally, add visual feedback if max length is reached or exceeded
        if (currentLength > 500) {
            currentCharCountSpan.style.color = 'var(--error-color)';
        } else {
            currentCharCountSpan.style.color = '#666';
        }
    });

    // --- Convert Button Logic ---
    convertButton.addEventListener('click', async () => {
        const originalText = originalTextarea.value.trim();
        let selectedTarget = null;
        for (const radio of targetSelectionRadios) {
            if (radio.checked) {
                selectedTarget = radio.value;
                break;
            }
        }

        // Clear previous messages
        errorMessage.style.display = 'none';
        feedbackMessage.style.display = 'none';
        copyButton.style.display = 'none';
        convertedTextDisplay.textContent = '변환된 텍스트가 여기에 표시됩니다.';

        if (!originalText) {
            errorMessage.textContent = '변환할 텍스트를 입력해주세요.';
            errorMessage.classList.add('active');
            errorMessage.style.display = 'block'; // Make sure it's visible
            return;
        }

        if (!selectedTarget) {
            errorMessage.textContent = '변환 대상을 선택해주세요.';
            errorMessage.classList.add('active');
            errorMessage.style.display = 'block'; // Make sure it's visible
            return;
        }

        convertButton.textContent = '변환 중...';
        convertButton.disabled = true;
        errorMessage.classList.remove('active'); // Hide any previous error message

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: originalText, target: selectedTarget }),
            });

            const data = await response.json();

            if (response.ok) {
                convertedTextDisplay.textContent = data.converted_text;
                copyButton.style.display = 'inline-block'; // Show copy button on success
            } else {
                errorMessage.textContent = data.error || '알 수 없는 오류가 발생했습니다.';
                errorMessage.classList.add('active');
                errorMessage.style.display = 'block'; // Make sure it's visible
                convertedTextDisplay.textContent = '변환 실패.';
            }
        } catch (error) {
            console.error('Fetch error:', error);
            errorMessage.textContent = '서버와 통신 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요.';
            errorMessage.classList.add('active');
            errorMessage.style.display = 'block'; // Make sure it's visible
            convertedTextDisplay.textContent = '변환 실패.';
        } finally {
            convertButton.textContent = '변환하기';
            convertButton.disabled = false;
        }
    });

    // --- Copy Button Logic ---
    copyButton.addEventListener('click', async () => {
        const textToCopy = convertedTextDisplay.textContent;
        try {
            await navigator.clipboard.writeText(textToCopy);
            feedbackMessage.textContent = '복사되었습니다!';
            feedbackMessage.classList.add('success');
            feedbackMessage.style.display = 'block';
            setTimeout(() => {
                feedbackMessage.style.display = 'none';
                feedbackMessage.classList.remove('success');
            }, 2000); // Hide message after 2 seconds
        } catch (err) {
            console.error('클립보드 복사 실패:', err);
            errorMessage.textContent = '클립보드 복사에 실패했습니다.';
            errorMessage.classList.add('active');
            errorMessage.style.display = 'block';
            setTimeout(() => {
                errorMessage.style.display = 'none';
                errorMessage.classList.remove('active');
            }, 3000);
        }
    });
});