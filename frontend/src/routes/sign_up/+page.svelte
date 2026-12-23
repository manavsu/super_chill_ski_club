<script lang="ts">
	import { goto } from '$app/navigation';

	import Title from '$lib/components/title.svelte';
	import Text from '$lib/components/text.svelte';
	import Error from '$lib/components/error.svelte';
	import Button from '$lib/components/button.svelte';
	import Loader from '$lib/components/loader.svelte';
	import Input from '$lib/components/input.svelte';
	import Nav from '$lib/nav.svelte';
	import { createUser } from '$lib/api';
	import { type NewUserConstruct } from '$lib/types/user';

	let email = $state('');
	let password = $state('');
    let username = $state('');
	let form_submitted = $state(false);
	let loading = $state(false);
	let error_message: string | null = $state(null);

	async function handleSubmit(event: Event) {
		loading = true;
		error_message = null;
		form_submitted;
		event.preventDefault();
		const user = { email, password, username } as NewUserConstruct;
		try {
			await createUser(user);
			console.log('User created.');
			goto('/explore');
		} catch (error: any) {
			console.error('Error creating user:', error);
			error_message = error.message;
		}
		loading = false;
		form_submitted = true;
	}
</script>

<div class="flex h-dvh flex-col">
	<Nav />
	<div class="scrollable mx-auto flex grow flex-col justify-center overflow-auto overscroll-contain gap-8">
		<form onsubmit={handleSubmit} class="flex w-96 flex-col gap-12 {loading ? 'animate-pulse' : ''}">
			<Input type="email" id="Email" bind:value={email}>Email:</Input>
            <Input type="text" id="Username" bind:value={username}>Username:</Input>
			<Input type="password" id="Password" bind:value={password}>Password:</Input>
			<Button type="submit" disabled={loading}>Sign Up</Button>
		</form>
		<div class="overflow-hidden transition-all duration-1000 ease-in-out {!loading && form_submitted && error_message != null ? 'h-7 w-96' : 'h-0 w-0'}">
			<Error>{error_message}</Error>
		</div>
	</div>
</div>
