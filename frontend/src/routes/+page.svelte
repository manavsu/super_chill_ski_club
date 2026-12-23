<script lang="ts">
	import Title from '$lib/components/title.svelte';
	import Text from '$lib/components/text.svelte';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/button.svelte';
	import Nav from '$lib/nav.svelte';
</script>

<div class="flex h-dvh flex-col">
	<Nav />
	<div class="scrollable mx-auto flex w-96 grow flex-col justify-center gap-4 overflow-auto overscroll-contain">
		<Title>Super Chill Ski Club</Title>
		<Text>We like skiing!! (and boarding)</Text>
		<Text>Upload, view, and share your favorite ski and snowboarding moments with the community.</Text>
		<div class="flex flex-row justify-start gap-4">
			<Button onclick={() => goto('/explore')}>Explore</Button>
		</div>
	</div>
</div>
