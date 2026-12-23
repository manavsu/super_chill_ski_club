<script lang="ts">
	import '../app.css';
	let { children } = $props();
</script>

{@render children()}

<style lang="postcss">
	:global(html) {
		background-color: theme(colors.gray.950);
		color: theme(colors.white);
	}

	:global(.clickable) {
		@apply hover:border-blue-500 hover:text-blue-500 active:border-blue-800 active:text-blue-800 active:decoration-blue-800;
	}

	:global(.scrollable) {
		@apply scrollbar scrollbar-thin scrollbar-thumb-blue-800 scrollbar-track-transparent;
	}
</style>
