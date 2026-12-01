---
title: "Fresh Paint on the Shed: Designing the lickylips Brand & Shipping a Custom WordPress Theme in a Day"
description: "How I ditched page builders, parked the merch shop, and partnered with AI to design a Warm Retro Workshop brand and ship an 89 KB custom WordPress theme in a day."
pubDate: 2026-11-30
pillar: retro
wpId: 282
wpSlug: "fresh-paint-on-the-shed"
---

<p class="wp-block-paragraph">If you wandered onto <a href="https://lickylip.net">lickylip.net</a> any time over the past couple of years, you’d be forgiven for thinking the lights were off. My last proper post was the <a href="https://lickylip.net/index.php/2024/12/28/jackpot-calculator-2/">Jackpot Calculator</a> back in December 2024.</p>



<p class="wp-block-paragraph">It’s not that nothing happened in the shed since then; far from it. Between building out a homelab, reviving cheap retro handhelds, wiring up Home Assistant automations, flying RC planes, and building random utilities for softball, my Obsidian vault has been bursting at the seams. The problem was the website itself. Somewhere along the way, it had drifted into a heavier setup (Inspiro + Elementor + a WooCommerce/Gelato print-on-demand shop) that felt more like an unmaintained storefront than a personal maker’s notebook. Every time I thought about publishing a quick note, the friction put me off.</p>



<p class="wp-block-paragraph">So today I tore the clutter back out, gave the shed a fresh coat of paint, and rebuilt the site around the philosophy that got me writing in the first place: Nicole van der Hoeven’s <a href="https://www.youtube.com/watch?v=4zrs_vVRwD4"><strong>Learn in Public</strong></a> rule: don’t wait for a project to be finished or polished to share it; show your workings, mistakes and all.</p>



<hr class="wp-block-separator has-alpha-channel-opacity"/>



<h2 class="wp-block-heading">A Quick Note on AI (Showing My Workings)</h2>



<p class="wp-block-paragraph">Before I walk through what changed, I want to be upfront about how this got built in a single day: <strong>I partnered heavily with an AI coding and design assistant from start to finish.</strong></p>



<p class="wp-block-paragraph">Here’s how the division of labour actually worked:</p>



<ul class="wp-block-list">

<li><strong>What I brought:</strong> the taste, the constraints, the existing site history, and all the final calls: choosing the warm retro aesthetic, picking the four content pillars, deciding what to cut, and reviewing every screen until it felt like <em>me</em>.</li>


<li><strong>What AI did:</strong> acted as a tireless pair-programmer and graphic-asset generator, turning rough direction into a structured <code>DESIGN.md</code> spec, generating clean vector SVGs, spinning up an interactive browser preview (<code>brand-kit.html</code>), and writing the WordPress theme’s PHP, CSS, and vanilla JavaScript.</li>

</ul>



<p class="wp-block-paragraph">Normally, designing a brand system and coding a custom WordPress theme from scratch would swallow three or four weekends, and I’d stall halfway through. Using AI cleared that hurdle in an afternoon so I can get back to the fun part: building things and writing about them.</p>



<hr class="wp-block-separator has-alpha-channel-opacity"/>



<h2 class="wp-block-heading">Step 1: One Source of Truth (<code>DESIGN.md</code> &amp; the Brand Kit)</h2>



<p class="wp-block-paragraph">Instead of diving straight into WordPress customiser settings, I started by defining one cohesive identity (&#8220;The Workshop / Lab&#8221;) to tie together <code>lickylip.net</code>, YouTube (<code>@lickylips</code>), and self-hosted apps (<code>*.lickylips.me</code>).</p>



<p class="wp-block-paragraph">I landed on a <strong>Warm Retro Workshop</strong> aesthetic:</p>



<ul class="wp-block-list">

<li><strong>Surfaces:</strong> Dark-first <strong>Carbon Slate</strong> (<code>#13161B</code>) for headers, footers, code blocks, and YouTube graphics, paired with warm <strong>Workbench Paper</strong> (<code>#FAF8F4</code>) for comfortable long-form reading on the blog.</li>


<li><strong>Accents:</strong> <strong>Bench Amber</strong> (<code>#F59E0B</code>), inspired by <a href="https://www.youtube.com/@TechDweeb">TechDweeb</a>’s warm orange-on-dark handheld themes, alongside <strong>Workshop Teal</strong> (<code>#14B8A6</code>) carried forward from the old site.</li>


<li><strong>Typography:</strong> Three free Google Fonts: <strong>Space Grotesk</strong> for punchy headings, <strong>Plus Jakarta Sans</strong> for clean body copy, and <strong>JetBrains Mono</strong> for code blocks and metadata kickers.</li>

</ul>



<p class="wp-block-paragraph">To keep the site focused, everything now sits under <strong>four colour-coded Content Pillars</strong>:</p>



<ul class="wp-block-list">

<li><strong>Homelab &amp; Code</strong> (<code>#14B8A6</code> Workshop Teal) &#8211; Proxmox, TrueNAS, Home Assistant, Obsidian, scripts, and micro-apps</li>


<li><strong>Retro &amp; Builds</strong> (<code>#F59E0B</code> Bench Amber) &#8211; RomM, handhelds, arcade builds, woodworking, and crafts</li>


<li><strong>RC Flight</strong> (<code>#38BDF8</code> Sky Cobalt) &#8211; Fingal MFC, maiden flights, and model aircraft</li>


<li><strong>Community</strong> (<code>#F43F5E</code> Signal Coral) &#8211; Navan Dragons softball, dodgeball, and music bingo</li>

</ul>



<p class="wp-block-paragraph">For the mark, we designed a chamfered octagonal <code>LL</code> hardware/aviation patch with four teal corner rivets. Because everything is pure vector SVG, the entire logo suite is tiny, ranging from <code>521 B</code> for the favicon up to <code>1.5 KB</code> for the full horizontal wordmarks.</p>



<figure class="wp-block-image size-large"><img fetchpriority="high" decoding="async" width="1840" height="440" src="/images/posts/fresh-paint-on-the-shed-5.png" alt="lickylips horizontal wordmark on dark Carbon Slate background" class="wp-image-280" srcset="/images/posts/fresh-paint-on-the-shed-5.png 1840w, /images/posts/fresh-paint-on-the-shed-3.png 300w, /images/posts/fresh-paint-on-the-shed-1.png 1024w, /images/posts/fresh-paint-on-the-shed-4.png 768w, /images/posts/fresh-paint-on-the-shed-2.png 1536w" sizes="(max-width: 1840px) 100vw, 1840px" /></figure>



<figure class="wp-block-image size-large"><img decoding="async" width="1840" height="440" src="/images/posts/fresh-paint-on-the-shed-10.png" alt="lickylips horizontal wordmark on light Workbench Paper background" class="wp-image-281" srcset="/images/posts/fresh-paint-on-the-shed-10.png 1840w, /images/posts/fresh-paint-on-the-shed-8.png 300w, /images/posts/fresh-paint-on-the-shed-6.png 1024w, /images/posts/fresh-paint-on-the-shed-9.png 768w, /images/posts/fresh-paint-on-the-shed-7.png 1536w" sizes="(max-width: 1840px) 100vw, 1840px" /></figure>



<hr class="wp-block-separator has-alpha-channel-opacity"/>



<h2 class="wp-block-heading">Step 2: Shipping an 89 KB Custom WordPress Theme (<code>lickylips Workshop v1.0.0</code>)</h2>



<p class="wp-block-paragraph">With the design tokens locked in, I ditched the page builder and shipped a standalone custom theme: <strong><code>lickylips Workshop v1.0.0</code></strong>.</p>



<p class="wp-block-paragraph">The entire packaged theme zip weighs in at <strong>89 KB</strong>, with a <code>27 KB</code> stylesheet (<code>theme.css</code>), <code>2.7 KB</code> of vanilla JavaScript (<code>theme.js</code>, just 82 lines), zero jQuery, and zero Elementor bloat.</p>



<p class="wp-block-paragraph">A few small engineering details made it a joy to put together (and give me a chance to test the new code blocks live):</p>



<h3 class="wp-block-heading">1. Zero-Flash Dark / Warm Paper Toggle</h3>



<p class="wp-block-paragraph">Nothing ruins a dark-mode toggle faster than a blinding white flash on page load. A tiny inline script runs right at priority <code>1</code> in <code>wp_head</code> (<code>functions.php</code>) to check <code>localStorage</code> and set <code>data-theme</code> on <code>&lt;html&gt;</code> before the browser paints a single pixel:</p>



<pre class="wp-block-code"><code>$default_mode = get_theme_mod( 'lickylips_default_theme_mode', 'light' );
?&gt;
&lt;script&gt;
(function() {
	try {
		var saved = localStorage.getItem('ll-theme-mode');
		var mode = saved ? saved : '&lt;?php echo esc_js( $default_mode ); ?&gt;';
		document.documentElement.setAttribute('data-theme', mode);
	} catch (e) {
		document.documentElement.setAttribute('data-theme', '&lt;?php echo esc_js( $default_mode ); ?&gt;');
	}
})();
&lt;/script&gt;</code></pre>



<h3 class="wp-block-heading">2. Automatic Pillar Badges</h3>



<p class="wp-block-paragraph">I didn’t want to manually pick a colour for every post. Instead, <code>inc/pillars.php</code> reads a post’s WordPress categories and tags and automatically stamps the right pillar badge (falling back to <code>LAB NOTE</code> in Workshop Teal if nothing matches):</p>



<pre class="wp-block-code"><code>function lickylips_get_pillars() {
	return array(
		'homelab' =&gt; array(
			'slug'     =&gt; 'homelab',
			'label'    =&gt; __( 'Homelab &amp; Code', 'lickylips-workshop' ),
			'short'    =&gt; 'HOMELAB // CODE',
			'color'    =&gt; '#14B8A6',
			'keywords' =&gt; array(
				'homelab', 'home-lab', 'code', 'coding', 'automation', 'proxmox',
				'truenas', 'home-assistant', 'obsidian', 'wordpress', 'script',
				'scripts', 'self-hosted', 'docker', 'linux', 'n8n', 'openproject',
				'tech', 'apps', 'software', 'ai',
			),
		),
		'arcade'  =&gt; array(
			'slug'     =&gt; 'arcade',
			'label'    =&gt; __( 'Retro &amp; Builds', 'lickylips-workshop' ),
			'short'    =&gt; 'RETRO // BUILDS',
			'color'    =&gt; '#F59E0B',
			'keywords' =&gt; array(
				'retro', 'arcade', 'builds', 'build', 'gaming', 'handheld',
				'handhelds', 'romm', 'woodworking', 'maker', 'crafts', 'craft',
				'diy', 'shed', 'workshop', 'hardware', '3d-print', 'electronics',
			),
		),
		// ...plus 'flight' (#38BDF8) and 'community' (#F43F5E)
	);
}</code></pre>



<h3 class="wp-block-heading">3. Built for Obsidian &rarr; WordPress</h3>



<p class="wp-block-paragraph">Since I write everything in Obsidian first, the reading layout is tuned specifically for notes: a comfortable <code>68ch</code> measure, dark Carbon Slate code blocks with a <code>4px</code> Workshop Teal left rail and a one-click <strong>Copy</strong> button in vanilla JS, plus a Full Width / Micro-App page template (<code>page-fullwidth.php</code>) so interactive utilities like the Jackpot Calculator have room to breathe.</p>



<hr class="wp-block-separator has-alpha-channel-opacity"/>



<h2 class="wp-block-heading">Step 3: Simplifying the Site (Subtraction Over Addition)</h2>



<p class="wp-block-paragraph">Building the theme was half the job; clearing out the clutter was the other half.</p>



<ul class="wp-block-list">

<li><strong>Parking the Merch Shop:</strong> I moved the WooCommerce store pages (<em>Shop</em>, <em>Cart</em>, <em>Checkout</em>, and <em>My Account</em>) back to draft and deactivated WooCommerce, Gelato Integration, WooPayments, Stripe Tax, and the Legacy REST API plugin. Nothing was deleted; the theme still keeps a conditional <code>4.2 KB</code> <code>woocommerce.css</code> stylesheet ready if I ever decide to flip the shop back on.</li>


<li><strong>Trimming the Navigation:</strong> I moved the older standalone pages out to draft and trimmed the header menu down to <strong>Home</strong> only so the site stays focused on the blog.</li>


<li><strong>REST API Polish:</strong> A quick call to the WordPress REST API cleared the old theme logo so the crisp SVG wordmark renders cleanly in the header, and uploaded a fresh <code>512×512</code> PNG of the octagonal <code>LL</code> badge as the live site icon.</li>

</ul>



<hr class="wp-block-separator has-alpha-channel-opacity"/>



<h2 class="wp-block-heading">What’s Next on the Workbench</h2>



<p class="wp-block-paragraph">Now that the shed has a fresh lick of paint and zero excuses left between Obsidian and the live web, here’s what I’m queuing up to write next:</p>



<ul class="wp-block-list">

<li><strong>Reviving Two Cheap Retro Handhelds (RG35XX &amp; K36)</strong> alongside a self-hosted <strong>RomM</strong> arcade library, including the weird <code>.srm</code> save bug that broke <em>Super Mario World</em> and building an ArkOS-native theme from scratch.</li>


<li><strong>Ditching Lidarr</strong> in favour of an eclectic self-hosted music stack (<code>slskd</code> + <code>Beets</code> + Jellyfin + an automated Saturday morning Irish Top 40 sync).</li>


<li><strong>Practical Homelab Resilience:</strong> OPNsense High Availability with automatic 4G VLAN failover, plus off-peak TrueNAS cloud backups and a bare-metal recovery runbook.</li>


<li><strong>Home Assistant Tinkering:</strong> Unlocking a cheap mmWave presence sensor with a custom ZHA quirk and automating a 5-minute morning stretching habit.</li>

</ul>



<p class="wp-block-paragraph">Have a poke around, give the <strong>Dark / Paper</strong> toggle in the top right a click, and let me know if anything looks wonky on your phone. Good to be back at the bench.</p>
