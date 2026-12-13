#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main( int argc, char* argv[] ) {
	if ( argc != 2 ) {
		(void)fprintf( stderr, "Uso: test <binary XOR>" );
		return EXIT_FAILURE;
	}

	char* input = argv[1];
	char* endptr;
	long value = strtol( input, &endptr, 2 );
	if ( *endptr != '\0' || input[0] == '-' || value < 0 || value > 0xFF ) {
		(void)fprintf( stderr, "XOR input inválido\n" );
		return EXIT_FAILURE;
	}
	unsigned char bin_input = (unsigned char)value;

	unsigned char buf[4096];
	size_t n;

	while ( ( n = fread( buf, 1, sizeof( buf ), stdin ) ) > 0 ) {
		for ( size_t i = 0; i < n; i++ ) {
			buf[i] ^= bin_input;
		}

		if ( fwrite( buf, 1, n, stdout ) != n ) {
			perror( "fwrite" );
			return EXIT_FAILURE;
		}
	}

	if ( ferror( stdin ) || fflush( stdout ) == EOF ) {
		perror( "I/O error" );
		return EXIT_FAILURE;
	}

	return EXIT_SUCCESS;
}
