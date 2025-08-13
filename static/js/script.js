document.addEventListener('DOMContentLoaded', () => {
    const generateBtn = document.getElementById('generate-btn');
    const promptInput = document.getElementById('prompt-input');
    const storyOutput = document.getElementById('story-output');

    generateBtn.addEventListener('click', async () => {
        const prompt = promptInput.value;
        if (!prompt) {
            alert('Please enter a prompt.');
            return;
        }

        storyOutput.innerHTML = '<p>Generating your story...</p>';

        try {
            const response = await fetch('/api/generate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ prompt: prompt }),
            });

            if (!response.ok) {
                throw new Error('Network response was not ok.');
            }

            const data = await response.json();
            displayStory(data);

        } catch (error) {
            console.error('Error generating story:', error);
            storyOutput.innerHTML = '<p>Sorry, something went wrong. Please try again.</p>';
        }
    });

    function displayStory(story) {
        storyOutput.innerHTML = `
            <h2>${story.title}</h2>

            <h3>Plot</h3>
            <p>${story.plot}</p>

            <h3>Characters</h3>
            <ul>
                ${story.characters.map(char => `<li><strong>${char.name}:</strong> ${char.description}</li>`).join('')}
            </ul>

            <h3>World Lore</h3>
            <ul>
                ${story.lore.map(item => `<li>${item}</li>`).join('')}
            </ul>
        `;
    }
});
