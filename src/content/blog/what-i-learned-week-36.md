---
title: "What I Learned – Week 36"
description: "Another Full week of learning new things. I feel like a whole new world of possibilities is opening up to me and my Youtube…"
pubDate: 2023-09-11
pillar: homelab
wpId: 76
wpSlug: "what-i-learned-week-36"
---

<p class="wp-block-paragraph">Another Full week of learning new things. I feel like a whole new world of possibilities is opening up to me and my Youtube Feed isn&#8217;t all just minecrafters any more 🙂</p>



<p class="wp-block-paragraph">Docker/Portainer</p>



<p class="wp-block-paragraph">Deployed an Ubuntu server on my proxmox hypervisor and used it as a Docker host. I put Portainer on it (a front end for docker so you don&#8217;t have to do everything from the command line). There are a lot more containers available for docker than the native proxmox containers and it&#8217;s way more popular, but it&#8217;s been a much steeper learning curve than proxmox has. I&#8217;ve managed to deploy a few containers and am getting the hang of it. but if I can run something natively in proxmox I&#8217;ll be doing that for now.</p>



<p class="wp-block-paragraph">Deploying WordPress From Proxmox</p>



<p class="wp-block-paragraph">I put a wordpress container on proxmox and set it up as a demo site to see how easy it was. I&#8217;ve not deployed wordpress anywhere since right after I left college. I used it on my old redbrick site and loved it. 20 years later it seems to have only gotten better. But still takes a lot of tweaks to get it up and running the way you want it. So once I got that done I configured the container as a template and I&#8217;ve been able to spin up multiple wordpress instances for different sites all ready to go with a few clicks. </p>



<p class="wp-block-paragraph">Heimdall</p>



<p class="wp-block-paragraph">This sever has me scratching my head a bit. On the surface it&#8217;s just a page full of links (not much better than just putting bookmarks on a chrome new tab screen. But it can query the sites that it is linking to and give you live stats about the load and state of the server at a glance. I&#8217;ve only scratched the surface on this so far so I&#8217;ll see how this goes.</p>



<p class="wp-block-paragraph">Reverse Proxy with Nginx</p>



<p class="wp-block-paragraph"><a href="https://www.nginx.com/">NginX</a> is a revers proxy that lets you route incoming requests to the right host in your network. This one was a tricky one. I had a few different things on the go and they conflicted with each other. I got this running in a docker container and it took a while but I got it up and running as a reverse proxy using <a href="http://www.duckdns.org">duckdns</a> to host the domain. At the same time I was setting up SSL to get rid of some of the pesky ssl alerts I was seeing on my internal deployments like open project. However I was also setting up Passbolt, a password manager application. Google didn&#8217;t like that one bit and marked my domain as suspicious so I had to go through a lot of hoops to get that warning removed from the domain. I&#8217;ve put passbolt on the back burner but Nginx is set up and running so I&#8217;m able to access my various internal sites externally without having to mess around with the port forwarding settings on my routers (I have to set it up on the external router and the google WiFi mesh router). </p>



<p class="wp-block-paragraph">Open Project API</p>



<p class="wp-block-paragraph">I&#8217;m still wrestling with this one. The goal of this bit of learning is to be able to pull project data from open project along with hours worked on a project into a google sheet that can then be used to generate an invoice. This would be very useful to anyone who wanted to use open project to run a business. It took a lot of time to figure out the authentication and in the end I had to go to <a href="https://www.reddit.com/r/openproject/comments/16aw7ft/help_accessing_the_api/">reddit</a> to ask for help, which I got with gratitude and was able to access the API. Now I&#8217;m figuring out the schema of the responses to be able to pull the information I need and then put it into a sheet. It&#8217;s difficult but I&#8217;m getting more comfortable with working with APIs cos of this and it will help me improve in other projects in the future. </p>
