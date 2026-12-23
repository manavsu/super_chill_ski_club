<script lang="ts">
	import type { HTMLInputTypeAttribute } from "svelte/elements";
    let {children, id, type, value = $bindable(), required=false}: {children: any, id: string, type: HTMLInputTypeAttribute, value:any, required?:boolean} = $props();
</script>

<div class="flex w-full flex-col">
    <label for={id} class="text-xl">{@render children()}</label>
    <input {id} {type} class="border-b-2 text-xl border-white bg-transparent focus:outline-none" bind:value={value} {required} />
</div>