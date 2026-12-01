---
title: "Jackpot Calculator"
description: "Background I need a web app that I can enter the last date that a Bingo Jackpot was last won. The jackpot of 200…"
pubDate: 2024-12-28
pillar: community
wpId: 219
wpSlug: "jackpot-calculator-2"
---

<hr />
<h1>Background</h1>
<p>I need a web app that I can enter the last date that a Bingo Jackpot was last won. The jackpot of 200 euro is won if someone fills a bingo panel in fewer than 40 calls in the first bingo game. If the jackpot isn&#8217;t won 50 euro is added to the jackpot and another call is added to the number of calls required. I&#8217;d like to make an app that can be accessed on a phone. you enter the date that the jackpot was last won and it lists out the jackpot and number of calls each week from then to the day it is run.</p>
<h1>Description</h1>
<p>The <code>calculateJackpot()</code> function calculates and displays the jackpot amount and number of calls for a certain number of weeks since the last jackpot win. Here&#8217;s a breakdown of how it works:</p>
<p><strong>1. Get the Last Won Date:</strong></p>
<ul>
<li><code>const lastWonDate = new Date(document.getElementById("lastWonDate").value);</code>
<ul>
<li>This line gets the date entered by the user in an input field with the ID &#8220;lastWonDate&#8221; and converts it into a <code>Date</code> object.</li>
</ul>
</li>
</ul>
<p><strong>2. Calculate Weeks Since Last Win:</strong></p>
<ul>
<li><code>const today = new Date();</code>
<ul>
<li>Gets today&#8217;s date.</li>
</ul>
</li>
<li><code>const weeksSinceWin = Math.ceil((today - lastWonDate) / (7 * 24 * 60 * 60 * 1000));</code>
<ul>
<li>Calculates the difference in milliseconds between today and the last won date.</li>
<li>Divides the difference by the number of milliseconds in a week to get the number of weeks.</li>
<li><code>Math.ceil()</code> rounds the result up to the nearest whole number to get the number of whole weeks since the last win.</li>
</ul>
</li>
</ul>
<p><strong>3. Initialize Variables:</strong></p>
<ul>
<li><code>let jackpot = 200;</code>
<ul>
<li>Sets the initial jackpot amount to €200.</li>
</ul>
</li>
<li><code>let calls = 40;</code>
<ul>
<li>Sets the initial number of calls to 40.</li>
</ul>
</li>
<li><code>let resultsHTML = "";</code>
<ul>
<li>Creates an empty string to store the HTML output.</li>
</ul>
</li>
</ul>
<p><strong>4. Loop Through Weeks:</strong></p>
<ul>
<li><code>for (let i = 1; i &lt;= weeksSinceWin; i++) { ... }</code>
<ul>
<li>This loop iterates through each week since the last win, starting from week 1.</li>
</ul>
</li>
</ul>
<p><strong>5. Calculate Date for Each Week:</strong></p>
<ul>
<li><code>const currentDate = new Date(lastWonDate);</code>
<ul>
<li>Creates a new <code>Date</code> object for the current week, starting with the last won date.</li>
</ul>
</li>
<li><code>currentDate.setDate(lastWonDate.getDate() + (i * 7));</code>
<ul>
<li>Adds <code>i * 7</code> days to the last won date to get the date of the current week.</li>
</ul>
</li>
</ul>
<p><strong>6. Format the Date:</strong></p>
<ul>
<li><code>const options = { year: 'numeric', month: '2-digit', day: '2-digit' };</code>
<ul>
<li>Defines options for formatting the date in European format (dd/mm/yyyy).</li>
</ul>
</li>
<li><code>const formattedDate = currentDate.toLocaleDateString('en-GB', options);</code>
<ul>
<li>Formats the <code>currentDate</code> using the specified options.</li>
</ul>
</li>
</ul>
<p><strong>7. Build the Output HTML:</strong></p>
<ul>
<li><code>resultsHTML += Week ${i} (${formattedDate}): Jackpot - €${jackpot}, Calls - ${calls}&lt;br&gt;</code>;`
<ul>
<li>Appends a line of HTML to <code>resultsHTML</code> with the week number, formatted date, current jackpot amount, and number of calls.</li>
</ul>
</li>
</ul>
<p><strong>8. Update Jackpot and Calls:</strong></p>
<ul>
<li><code>jackpot += 50;</code>
<ul>
<li>Increases the jackpot by €50 for each week.</li>
</ul>
</li>
<li><code>calls += 1;</code>
<ul>
<li>Decreases the number of calls by 1 for each week.</li>
</ul>
</li>
</ul>
<p><strong>9. Display the Results:</strong></p>
<ul>
<li><code>document.getElementById("results").innerHTML = resultsHTML;</code>
<ul>
<li>Sets the <code>innerHTML</code> of an HTML element with the ID &#8220;results&#8221; to display the generated <code>resultsHTML</code>.</li>
</ul>
</li>
</ul>
<p><strong>In summary, this function takes a date input, calculates how many weeks have passed since that date, and then generates a report showing how the jackpot and number of calls would change over those weeks.</strong></p>
<h1>Code</h1>
<pre><code class="language-javascript">function calculateJackpot() {
    const lastWonDate = new Date(document.getElementById("lastWonDate").value);
    const today = new Date();
    const weeksSinceWin = Math.ceil((today - lastWonDate) / (7 * 24 * 60 * 60 * 1000)); 

    let jackpot = 500;
    let calls = 50;
    let resultsHTML = "";

    for (let i = 1; i &lt;= weeksSinceWin; i++) {
        // Calculate the date for the current week
        const currentDate = new Date(lastWonDate);
        currentDate.setDate(lastWonDate.getDate() + (i * 7)); // Add i weeks to the last won date

        // Format the date (e.g., "dd/mm/yyyy") - adjust to your preferred format
        const options = { year: 'numeric', month: '2-digit', day: '2-digit' };
        const formattedDate = currentDate.toLocaleDateString('en-GB', options); // Using European date format

        resultsHTML += `Week ${i} (${formattedDate}): Jackpot - €${jackpot}, Calls - ${calls}&lt;br&gt;`;
        jackpot += 50;
        calls -= 1;
    }

    document.getElementById("results").innerHTML = resultsHTML;
}
</code></pre>
<h2>HTML</h2>
<p>This is the HTML that I need to embed in a page to make this work&#8230;</p>
<pre><code class="language-html">&lt;label for="lastWonDate"&gt;Last Jackpot Won Date:&lt;/label&gt;
    &lt;input type="date" id="lastWonDate" value="2024-11-03"&gt; 
    &lt;button onclick="calculateJackpot()"&gt;Calculate&lt;/button&gt;
    &lt;h2&gt;Results&lt;/h2&gt;
    &lt;div id="results"&gt;&lt;/div&gt;
    &lt;script src="https://www.lickylip.net/bingo-calculator/script.js"&gt;&lt;/script&gt;
</code></pre>
<h2>Test</h2>
<h1>Documentation Links</h1>
<p><a href="https://lickylip.net/index.php/jackpot-calculator/">Deployed Site</a></p>
<h1>Log</h1>
<h2>[[2024-12-07]]</h2>
<p>I tried doing this as an apps script web app but that wasn&#8217;t doing what I wanted. So reverted to just doing a JavaScript. This is the first time I&#8217;ve one like this. So going to publish this and try and do more js projects in future.</p>
<h2>[[2024-12-27]]</h2>
<p>Starts at 200 and 40 calls</p>
