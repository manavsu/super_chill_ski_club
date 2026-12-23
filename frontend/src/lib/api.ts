import { type NewUserConstruct, type UserLoginConstruct } from '$lib/types/user';
import { type UploadUrl } from './types/upload';

export const BASE_URL: string = 'http://localhost:8000';

export async function createUser(user: NewUserConstruct) {
	const response = await fetch(`${BASE_URL}/user`, {
		method: 'POST',
		headers: {
			'Content-Type': 'application/json'
		},
		body: JSON.stringify(user)
	});
	if (!response.ok) {
		throw new Error('Failed to create user: ' + response.statusText);
	}
}

export async function loginUser(user: UserLoginConstruct) {
	const response = await fetch(`${BASE_URL}/login`, {
		method: 'POST',
		headers: {
			'Content-Type': 'application/json'
		},
		body: JSON.stringify(user)
	});
	if (!response.ok) {
		const error = await response.json();
		throw new Error(error.detail);
	}
	const data = await response.json();
	localStorage.setItem('access_token', data.access_token);
}

export async function UploadFile(upload_file: File) {
	const token = localStorage.getItem('access_token');
	if (!token) {
		throw new Error('No access token found');
	}

	let response = await fetch(`${BASE_URL}/upload`, {
		method: 'POST',
		headers: {
			Authorization: `Bearer ${token}`,
			'Content-Type': 'application/json'
		},
		body: JSON.stringify({ file: upload_file.name })
	});

	if (!response.ok) {
		throw new Error('Failed to initiate file upload: ' + response.statusText);
	}

	const { url, object_name } = await response.json();

	const upload_response = await fetch(url, {
		method: 'PUT',
		body: upload_file
	});

	if (!upload_response.ok) {
		throw new Error('Failed to upload file: ' + upload_response.statusText);
	}

	response = await fetch(`${BASE_URL}/upload/complete`, {
		method: 'POST',
		headers: {
			Authorization: `Bearer ${token}`,
			'Content-Type': 'application/json'
		},
		body: JSON.stringify({ object_name })
	});

	if (!response.ok) {
		throw new Error('Failed to complete file upload: ' + response.statusText);
	}
}

export async function GetExploreFeed() {
	const response = await fetch(`${BASE_URL}/explore`);

	if (!response.ok) {
		throw new Error('Failed to fetch explore feed: ' + response.statusText);
	}

	return (await response.json()) as UploadUrl[];
}

export async function GetUserUploads() {
	const token = localStorage.getItem('access_token');
	if (!token) {
		throw new Error('No access token found');
	}

	const response = await fetch(`${BASE_URL}/user/uploads`, {
		method: 'GET',
		headers: {
			Authorization: `Bearer ${token}`,
			'Content-Type': 'application/json'
		}
	});

	if (!response.ok) {
		throw new Error('Failed to fetch user uploads: ' + response.statusText);
	}

	return (await response.json()) as UploadUrl[];
}

export async function deleteUpload(upload: UploadUrl) {
	const token = localStorage.getItem('access_token');
	if (!token) {
		throw new Error('No access token found');
	}

	const response = await fetch(`${BASE_URL}/uploads`, {
		method: 'DELETE',
		headers: {
			Authorization: `Bearer ${token}`,
			'Content-Type': 'application/json'
		},
		body: JSON.stringify(upload)
	});

	if (!response.ok) {
		throw new Error('Failed to delete upload: ' + response.statusText);
	}
}
