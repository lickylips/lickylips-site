---
title: "What I learned – Week 34"
description: "I’m Trying something new…again. I want to log what I’ve learned in a week. This feels like a good week to start this ‘cos…"
pubDate: 2023-09-06
pillar: homelab
wpId: 54
wpSlug: "what-i-learned-week-34"
---

<p class="wp-block-paragraph">I&#8217;m Trying something new&#8230;again. I want to log what I&#8217;ve learned in a week. This feels like a good week to start this &#8216;cos I learned a lot! The goal is for these weekly posts to help me write more, help me reflect on things I&#8217;ve learned, and encourage me to keep learning to I have more to write about. Let&#8217;s kick it off with Open Project</p>



<h2 class="wp-block-heading">Open Project</h2>



<figure class="wp-block-image size-full is-resized"><img loading="lazy" decoding="async" src="https://lickylip.net/wp-content/uploads/2023/09/openproject-logo-centered-color.png" alt="" class="wp-image-56" style="width:200px;height:200px" width="200" height="200"/></figure>



<p class="wp-block-paragraph">I&#8217;ve been working on some new projects lately. I&#8217;m doing much better at keeping notes and tracking my projects but I want to also be able to plan my projects out in a way that will let me share the progress. </p>



<p class="wp-block-paragraph">In work we have all the tools we need for that so I assumed there were also loads of tools out there that were free to use. I looked at some sites but quickly found that there weren&#8217;t many free project management sites out there that did what I wanted. I went to the next layer down to look at what I could host myself. I looked at <a href="https://www.bugzilla.org/" title="">bugzilla</a> to be a back end for something I write myself in google sheets. This would work but would be a lot of work. So I looked into other tools out there that could be self hosted. </p>



<p class="wp-block-paragraph">I found a project called <a href="https://www.openproject.org/" title="">Open Project</a> and decided to give it a whirl. There are other tools out there like <a href="https://www.redmine.org/projects/redmine/wiki" title="">Redmine</a> and <a href="https://leantime.io/" title="">Leantime</a> that I could try out in the future but I set up a self hosted instance of Open Project and I&#8217;ve been enjoying it so far. It is very intuitive, turns out it&#8217;s a fork of redmine that has a lot of the better plugins integrated into the software. There is an enterprise version of this and they expose some of those features in the open source project behind a pay wall. Most of the stuff I need (like gantt charts, issue tracking, API etc) are all in the community version so happy days. It has a board view but all the useful features that make a kanban board valuable are kept behind the paywall. </p>



<p class="wp-block-paragraph">Overall it&#8217;s been going well. I&#8217;ve got two projects tracked on it so far. If it works for my personal projects I&#8217;ll start adding more projects. </p>



<hr class="wp-block-separator has-alpha-channel-opacity"/>



<h2 class="wp-block-heading">Proxmox</h2>



<figure class="wp-block-image size-full is-resized"><img loading="lazy" decoding="async" src="https://lickylip.net/wp-content/uploads/2023/09/299620161_559887609268220_2251620300367384002_n.png" alt="" class="wp-image-57" style="width:187px;height:187px" width="187" height="187"/></figure>



<p class="wp-block-paragraph">Looking into self hosting Open Project lead me down this road. I have a couple of Raspberry Pis in my project box from old ideas that I had so considered plugging one in and setting it up. But I have an old desktop running windows 10 (it was too slow to install windows 11 on it). I used to use it as a minecraft server but moved to Realms a while back so it&#8217;s been sitting powered off with a keyboard and monitor attached for the best part of a year. I booted it up and it ran like an absolute dog! Slow, couldn&#8217;t get remote desktop working, could barely even open chrome to do anything. I&#8217;d put docker desktop on this a while ago to play around and was tempted to try it for Open Project but the computer was just not up to it. </p>



<p class="wp-block-paragraph">I started to look for linux distros to put on the computer and found some YouTube videos recommending proxmox.  <a href="https://www.proxmox.com/en/" title="">Proxmox </a>VE is a free and open-source virtualisation platform based on Debian Linux. It allows you to run multiple operating systems on the same physical server, each in its own virtual machine (VM). It is a popular choice for businesses and individuals who need to run multiple applications or services on a single server. Proxmox VE is a powerful and versatile virtualisation platform that is easy to use and manage.</p>



<p class="wp-block-paragraph">Once I got it installed I very quickly had a linux container up and running with open project on it. Not long after that I had containers running bugzilla, wordpress and then Home Assistant. It&#8217;s opened up a world of self hosting options for me. And from looking at the CPU load of what I&#8217;m running I could fit a lot more on to this server. Though RAM will be the limiting factor fairly soon. I need to crack this sucker open and see if I can get some cheap RAM upgrades for it.</p>



<hr class="wp-block-separator has-alpha-channel-opacity"/>



<h2 class="wp-block-heading">Home Assistant</h2>



<figure class="wp-block-image size-full is-resized"><img loading="lazy" decoding="async" src="https://lickylip.net/wp-content/uploads/2023/09/home-assistant-icon-flat.png" alt="" class="wp-image-59" style="width:177px;height:177px" width="177" height="177"/></figure>



<p class="wp-block-paragraph">This is the next link in the open project chain. Once I got this set up and watched some YouTube videos on this I got very excited. I&#8217;ve looked at this before running on one of the old Raspberry Pi units I have. I even went so far as to buy a zigbee dongle to set up some hardware with it but put it on the back burner. This time I had a virtual machine running <a href="https://www.home-assistant.io/" title="">Home Assistant</a> (I tried putting docker on the proxmox instance but lost steam thinking about putting a container in a container). </p>



<p class="wp-block-paragraph">I got it all up and running very quickly and over the course of a day I put all the smart devices in my office onto Home Assistant and took them off their old systems as I went. By the end of the day I had 7 lights, two blinds and fan and a heater all set up and controlled from the web interface, google assistant and some smart switches I had. It was very exciting to see the different automations I can set up based on this so that will be some work that I&#8217;ll put in over the course of this week. </p>



<hr class="wp-block-separator has-alpha-channel-opacity"/>



<h2 class="wp-block-heading">Apps Script</h2>



<figure class="wp-block-image size-full is-resized"><img loading="lazy" decoding="async" src="https://lickylip.net/wp-content/uploads/2023/09/Google_Apps_Script.svg_.png" alt="" class="wp-image-60" style="width:188px;height:188px" width="188" height="188"/></figure>



<p class="wp-block-paragraph">Found a couple of useful features of<a href="https://developers.google.com/apps-script" title=""> Apps Script</a>. I use Apps Script a lot both in work and for stuff I do at home. Up to recently I&#8217;ve not been much of an object orientated programmer. So the first eye opener I had this week was using <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes" title="">Classes </a>in Apps Script. I know, hardly earth shattering. But it&#8217;s new to me so a world of possibilities are open to me!</p>



<p class="wp-block-paragraph">The other Apps Script feature I found this week was the <a href="https://developers.google.com/apps-script/reference/maps" title="">Maps service</a>. I was able to make a handy custom formula where you enter the Eircode of your start and destination and it returns the driving distance between them using directions from Google Maps. More possibilities available from this so looking forward to playing with this,</p>
