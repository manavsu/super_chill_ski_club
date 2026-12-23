<script lang="ts">
	import type { HTMLInputTypeAttribute } from 'svelte/elements';
	import Text from './text.svelte';
	import Button from './button.svelte';
	let { id, onchange, required = false, disabled = false }: { id: string; onchange: any; required?: boolean; disabled?: boolean } = $props();

	let added_file: File | null = $state(null);

	function handleChange(event: Event) {
		event.preventDefault();
		added_file = (event.target as HTMLInputElement).files?.[0] || null;
		onchange(event);
	}

	function getTruncatedFileName(file: File): string {
		const name = file.name;
		return name.length > 40 ? name.slice(0, 40) + '...' : name;
	}
</script>

<div class="flex w-full flex-col items-center gap-4">
	<input {id} onchange={handleChange} type="file" class="hidden" hidden={true} {required} {disabled} />
	<label for={id} class="w-fit rounded-xl border-2 py-4 px-6 text-4xl transition-all duration-200 ease-in-out hover:border-blue-500 hover:text-blue-500 active:border-blue-800 active:text-blue-800 active:decoration-blue-800">{added_file ? '✓' : '+'}</label>
	<div class="overflow-hidden transition-all duration-1000 ease-in-out {added_file != null ? 'h-7' : 'h-0'}">
        {#if added_file != null}
            <Text>{getTruncatedFileName(added_file)}</Text>
        {/if}
    </div>
</div>
