---
title: "What I Learned – Week 38"
description: "Clasp Clasp is a command line app for syncing with Apps Script projects. It allows me to edit apps script locally in a IDE…"
pubDate: 2023-09-25
pillar: homelab
wpId: 81
wpSlug: "what-i-learned-week-38"
---

<h2 class="wp-block-heading">Clasp</h2>



<p class="wp-block-paragraph">Clasp is a command line app for syncing with Apps Script projects. It allows me to edit apps script locally in a IDE like VS Code and then use git for change management. It&#8217;s been a real eye opener in terms of managing my apps script projects so I&#8217;m excited to use this going forward and I&#8217;ll try and publish some of the invoicing stuff I&#8217;ve been working on on github.</p>



<h2 class="wp-block-heading">Git/Github</h2>



<p class="wp-block-paragraph">I&#8217;ve been using github for ages to get various projects installed on my machine but I never really used it for managing my own projects. After getting VS Code set up for using CLASP I thought I might as well put some of the projects I&#8217;m working on up to github. It&#8217;s been reall good to get to know it and I&#8217;ll hopefully be publishing some of the projects on my site soon</p>



<h2 class="wp-block-heading">Uploading Files via Apps Script</h2>



<p class="wp-block-paragraph">This one took me most of the week to figure out. There were various suggestions online as to how to do it via a web app. I got the web app working multiple times but as soon as I added in the file upload part of the form the whole thing stopped working. In the end I just used a google form with an onSubmit() function to upload the file and then get the file details for processing once it was uploaded. Thiat seems to have worked very well.</p>
