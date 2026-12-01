---
title: "OpenProject Import to Google Sheets"
description: "I’ve been using OpenProject to track some of my personal projects for a while and I’ve had the need to import time entries from…"
pubDate: 2023-12-20
pillar: homelab
wpId: 121
wpSlug: "openproject-import-to-google-sheets"
---

<figure class="wp-block-post-featured-image"><img decoding="async" width="1506" height="686" src="/images/posts/openproject-import-to-google-sheets-6.png" class="attachment-post-thumbnail size-post-thumbnail wp-post-image" alt="openproject.org" style="object-fit:cover;" srcset="/images/posts/openproject-import-to-google-sheets-6.png 1506w, /images/posts/openproject-import-to-google-sheets-5.png 720w, /images/posts/openproject-import-to-google-sheets-3.png 300w, /images/posts/openproject-import-to-google-sheets-1.png 1024w, /images/posts/openproject-import-to-google-sheets-4.png 600w, /images/posts/openproject-import-to-google-sheets-2.png 1200w" sizes="(max-width: 1506px) 100vw, 1506px" /></figure>


<p class="wp-block-paragraph">I&#8217;ve been using <a href="https://www.openproject.org/">OpenProject</a> to track some of my personal projects for a while and I&#8217;ve had the need to import time entries from openproject into google sheets. I&#8217;d looked around online and couldn&#8217;t find a prebuilt way to do this automatically without exporting to excel format first and then uploading. Also I wanted it to sync and I wanted a reason to practice my coding so I gave a go to writing an <a href="https://www.google.com/script/start/">apps script</a> that will use the OpenProject API to sync projects over. </p>



<h2 class="wp-block-heading">Coding</h2>



<p class="wp-block-paragraph">I&#8217;m going to try and publish my coding projects here to help force me to actually finish them and write some documentation. I&#8217;ve started writing notes for my projects in obsidian so it shouldn&#8217;t be too hard and writing these will help me improve my skills at explaining what my code is doing. </p>



<p class="wp-block-paragraph">I&#8217;ve published the code on the <a href="https://github.com/lickylips/open-project-invoicing">gitHub project page</a></p>



<p class="wp-block-paragraph">A really useful tool while I was trying to work on this was <a href="https://web.postman.co/">postman</a>. This tool lets you test your API queries to see if they&#8217;re working. I&#8217;d never worked with a REST API before and it was a very steep learning curve. It took a lot of poking to make it work and understanding the <a href="https://www.openproject.org/docs/api/">openProject documentation </a> wasn&#8217;t easy for me. But with persistance I got it figured out. </p>



<p class="wp-block-paragraph">I&#8217;ve been learning to use <a href="https://code.visualstudio.com/">VSCode </a>for writing my apps scripts. Using <a href="https://developers.google.com/apps-script/guides/clasp">Clasp </a>to manage changes to the apps script project. For this project I installed the VSCode extension called <a href="https://sourcegraph.com/demo/cody?utm_source=google&amp;utm_medium=cpc&amp;utm_campaign=20359643422&amp;utm_term=coding%20assistant%20cody&amp;gad_source=1&amp;gclid=CjwKCAiAvoqsBhB9EiwA9XTWGYEA64TSpPd_VC_25Fh4E0EpAeDKFMgJz7ZYtNNa0P4oi0YE10m0DRoCl8QQAvD_BwE">Cody</a>. It&#8217;s an AI code writing assistant and it was really useful for the most part. it did make some mistakes that took me some troubleshooting to figure out but not more mistakes than I usually make and I got to save a lot of time writing functions that were easy but repetitive. </p>
