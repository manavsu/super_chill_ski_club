<script lang="ts">
    import Text from '$lib/components/text.svelte';
	let { children, onclick = () => {}, type = 'button', disabled = false }: { children: any; onclick?: () => void; type?: 'button' | 'reset' | 'submit'; disabled?: boolean } = $props();
</script>

<button {type} {onclick} {disabled} class="transition-all duration-200 ease-in-out hover:border-blue-500 hover:text-blue-500 active:border-blue-800 active:text-blue-800 active:decoration-blue-800 disabled:animate-pulse"><Text>{@render children()}</Text></button>
