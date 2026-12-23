<script lang="ts">
	let { children, onclick = () => {}, type = 'button', disabled = false }: { children: any; onclick?: () => void; type?: 'button' | 'reset' | 'submit'; disabled?: boolean } = $props();
</script>

<button {type} {onclick} {disabled} class="w-fit rounded-xl border-2 p-2 text-xl transition-all duration-200 ease-in-out hover:border-blue-500 hover:text-blue-500 active:border-blue-800 active:text-blue-800 active:decoration-blue-800 disabled:animate-pulse">{@render children()}</button>
