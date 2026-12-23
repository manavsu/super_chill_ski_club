<script lang="ts">
	import Text from '$lib/components/text.svelte';
	import { page } from '$app/state';
	let path = page.url.pathname;
</script>

<div class="order-last flex w-full flex-col sm:order-first">
	<div class="flex w-full flex-row justify-center">
		<a href="/" class="{path === '/' ? 'underline decoration-blue-500 underline-offset-4 ' : ''} clickable px-5 py-4 md:px-10 md:py-6"><Text>Home</Text></a>
		<a href="/explore" class="{path === '/explore' ? 'underline decoration-blue-500 underline-offset-4' : ''} clickable px-5 py-4 md:px-10 md:py-6"><Text>Explore</Text></a>
		<a href="/upload" class="{path === '/upload' ? 'underline decoration-blue-500 underline-offset-4' : ''} clickable px-5 py-4 md:px-10 md:py-6"><Text>Upload</Text></a>
		<a href="/login" class="{path === '/login' ? 'underline decoration-blue-500 underline-offset-4' : ''} clickable px-5 py-4 md:px-10 md:py-6"><Text>Login</Text></a>
	</div>
	<hr class="order-first mx-auto w-5/6 sm:order-last" />
</div>
