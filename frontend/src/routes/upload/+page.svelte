<script lang="ts">
	import Button from '$lib/components/button.svelte';
	import Error from '$lib/components/error.svelte';
	import Text from '$lib/components/text.svelte';
	import FileUpload from '$lib/components/file_upload.svelte';
	import Nav from '$lib/nav.svelte';
	import { UploadFile, GetUserUploads, deleteUpload } from '$lib/api';
	import { onMount } from 'svelte';
	import { type UploadUrl } from '$lib/types/upload';
	import Title from '$lib/components/title.svelte';
	import TextButton from '$lib/components/text_button.svelte';

	let file: File | null = $state(null);
	let loading: boolean = $state(false);
	let error_message: string | null = $state(null);
	let success: boolean = $state(false);
	let uploads: UploadUrl[] = $state([]);
	let delete_errors: Record<string, string> = $state({});
	let delete_loading: Record<string, boolean> = $state({});

	function onchange(event: Event) {
		event.preventDefault();
		file = (event.target as HTMLInputElement).files?.[0] || null;
		console.log('File changed');
	}

	async function handleUpload() {
		success = false;
		error_message = null;
		loading = true;
		try {
			await UploadFile(file!);

			await handleRefresh();
			success = true;
		} catch (error: any) {
			console.error('Error uploading file:', error);
			error_message = error.message;
		}
		loading = false;
	}

	async function handleDelete(upload: UploadUrl) {
		const object_name = upload.object_name;
		if (delete_errors[object_name]) {
			delete delete_errors[object_name];
		}
		delete_loading[object_name] = true;
		try {
			await deleteUpload(upload);
			handleRefresh();
		} catch (error: any) {
			console.error('Error deleting upload:', error);
			delete_errors[object_name] = error.message;
		}
		delete_loading[object_name] = false;
	}

	async function handleRefresh() {
		uploads = await GetUserUploads();
	}

	onMount(async () => {
		await handleRefresh();
	});
</script>

<div class="flex h-dvh flex-col">
	<Nav />
	<div class="scrollable flex grow flex-col overflow-auto overscroll-contain">
		<div class="mx-auto flex grow flex-col items-center justify-center gap-12 py-16">
			{#each uploads as upload}
				<div class="w-96">
					<!-- svelte-ignore a11y_media_has_caption -->
					<video class="rounded-xl" src={upload.url} controls></video>
					<!-- <a href={upload.url} download={upload.object_name}>
					<Text>{upload.object_name}</Text>
                </a> -->
					<Text>{upload.object_name}</Text>
					<TextButton onclick={() => handleDelete(upload)} disabled={delete_loading[upload.object_name]}>Delete</TextButton>
					<div class="overflow-hidden transition-all duration-1000 ease-in-out {!delete_loading[upload.object_name] && delete_errors[upload.object_name] != null ? 'h-7' : 'h-0'}">
						<Error>{delete_errors[upload.object_name]}</Error>
					</div>
				</div>
			{/each}
			<FileUpload id={'video'} {onchange} required={true} disabled={loading} />
			<div class="mx-auto overflow-hidden transition-all duration-1000 ease-in-out {file != null ? 'h-12' : 'h-0'}">
				<Button onclick={handleUpload} disabled={loading}>Upload</Button>
			</div>
			<div>
				<div class="overflow-hidden transition-all duration-1000 ease-in-out {!loading && error_message != null ? 'h-7' : 'h-0'}">
					<Error>{error_message}</Error>
				</div>
				<div class="overflow-hidden transition-all duration-1000 ease-in-out {!loading && success ? 'h-7' : 'h-0'}">
					<Text>File uploaded successfully!</Text>
				</div>
			</div>
		</div>
	</div>
</div>
