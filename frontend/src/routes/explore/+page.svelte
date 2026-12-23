<script lang="ts">
	import Title from '$lib/components/title.svelte';
	import Text from '$lib/components/text.svelte';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/button.svelte';
	import { GetExploreFeed } from '$lib/api';
	import { onMount } from 'svelte';
	import { type UploadUrl } from '$lib/types/upload';
	import Nav from '$lib/nav.svelte';

	let feed: UploadUrl[] = $state([]);
	async function getExploreFeed() {
		feed = await GetExploreFeed();
		console.log(feed);
	}

	onMount(() => {
		getExploreFeed();
	});
</script>

<div class="flex h-dvh flex-col">
	<Nav />
	<div class="scrollable flex grow flex-col overflow-auto overscroll-contain">
		<div class="mx-auto flex grow flex-col items-center justify-center gap-12 py-16">
			{#each feed as upload}
				<div class="max-w-96">
					<!-- svelte-ignore a11y_media_has_caption -->
					<video class="rounded-xl" src={upload.url} controls></video>
					<!-- <a href={upload.url} download={upload.object_name}>
					<Text>{upload.object_name}</Text>
                </a> -->
					<Text>{upload.object_name}</Text>
				</div>
			{/each}
		</div>
	</div>
</div>
